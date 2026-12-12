"""Merge stage: history.json, the history.js shim, and manifest.json from the git and docs
extracts, carrying the prior visualisation's settings (view, project identity, categories).

With `from_version` set, the output starts at that version - splice it onto the prior dataset
with `scripts/continue-history.py merge`.
Target: the repository named in gathering/config.json - edit this line to name it.
"""

from __future__ import annotations

import json
try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    tomllib = None
from collections import Counter, defaultdict
from datetime import datetime, timezone

from common import CONFIG, NOTES, OUT, REPO, WORKSPACE, is_open_era, read, vkey, write



def fallback_toml(text: str) -> dict:
    """Tiny manifest subset parser used only when tomllib is unavailable."""
    root, section = {}, None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip()
            root.setdefault(section, {})
            continue
        if section is None or "=" not in line:
            continue
        key, value = [part.strip() for part in line.split("=", 1)]
        def scalar(v):
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                return v[1:-1]
            return v
        def table(v):
            body = v.strip()[1:-1].strip()
            return {k.strip(): scalar(x) for k, x in
                    (part.split("=", 1) for part in body.split(",") if "=" in part)}
        if value.startswith("[") and value.endswith("]"):
            body = value[1:-1].strip()
            items = []
            if body:
                for part in body.split("},"):
                    part = part.strip().rstrip(",").strip()
                    if part.startswith("{"):
                        items.append(table(part + ("" if part.endswith("}") else "}")))
                    else:
                        items.append(scalar(part))
            value = items
        elif value.startswith("{") and value.endswith("}"):
            value = table(value)
        else:
            value = scalar(value)
        root[section][key] = value
    return root


def load_toml(text: str) -> dict:
    if tomllib is not None:
        return tomllib.loads(text)
    return fallback_toml(text)

CODE_CATS = {"feature", "change", "fix", "refactor", "chore", "release"}
REPORT_CATS = {"audit", "hunt", "review", "assessment", "proposal", "report", "comparison"}
GOD_FILE = 800
POSITIVE_VERDICTS = {"production-ready", "ready", "pass", "approved", "approve", "green"}
COMPLETE_WORDS = ("complete", "completed", "achieved", "reached", "shipped", "released",
                  "accepted", "passed", "approved")
CANONICAL_CATEGORIES = {"milestone": ("Milestones", "#fab005", 100),
                         "log": ("Log", "#69db7c", 350)}


def iso_day(value: str) -> datetime:
    return datetime.fromisoformat(value[:10])


def count_noun(count: int, one: str, many: str | None = None) -> str:
    plural = many or one + "s"
    return (f"no {plural}" if count == 0 else f"{count} {one if count == 1 else plural}")


def manifest_project_metadata() -> dict:
    """Conservatively collect declared project metadata from common manifests."""
    out = {}
    package = REPO / "package.json"
    if package.exists():
        try:
            data = json.loads(package.read_text(encoding="utf-8"))
            author = data.get("author")
            if isinstance(author, dict):
                author = author.get("name")
            authors = [author] if isinstance(author, str) and author else []
            for item in data.get("contributors") or []:
                name = item.get("name") if isinstance(item, dict) else item
                if isinstance(name, str) and name and name not in authors:
                    authors.append(name)
            if authors:
                out["authors"] = authors
            if isinstance(data.get("license"), str) and data["license"]:
                out["license"] = data["license"]
        except (OSError, json.JSONDecodeError):
            pass
    for name, section in (("pyproject.toml", "project"), ("Cargo.toml", "package")):
        path = REPO / name
        if not path.exists():
            continue
        try:
            data = load_toml(path.read_text(encoding="utf-8")).get(section, {})
            people = data.get("authors") or []
            authors = []
            for item in people:
                person = item.get("name") if isinstance(item, dict) else item
                if isinstance(person, str) and person:
                    authors.append(person)
            if authors and "authors" not in out:
                out["authors"] = authors
            license_value = data.get("license")
            if isinstance(license_value, dict):
                license_value = license_value.get("text") or license_value.get("file")
            if isinstance(license_value, str) and license_value and "license" not in out:
                out["license"] = license_value
        except (OSError, ValueError, AttributeError):
            pass
    return out


def clean_record(r: dict) -> dict:
    event = {"type": r["type"], "title": r["title"], "date": r["date"] or r["committed"][:10],
             "ref": r["ref"]}
    for key in ("archived", "summary", "score", "verdict", "findings", "revision",
                "subject_version"):
        if r.get(key):
            event[key] = r[key]
    if r["type"] == "milestone":
        evidence = f"{r['title']} {r.get('summary', '')}".lower()
        state = "reached" if any(word in evidence for word in COMPLETE_WORDS) else "planned"
        detail = {"kind": "declared", "state": state, "confidence": "high",
                  "basis": ["document"]}
        if r.get("subject_version"):
            detail["version"] = r["subject_version"]
        event["milestone"] = detail
    return event


def review_milestones(events: list[dict]) -> list[dict]:
    """Positive review checkpoints are corroborated progress-review milestones."""
    if CONFIG.get("milestone_inference", "moderate") == "off":
        return []
    out = []
    for event in events:
        verdict = str(event.get("verdict", "")).lower()
        if event.get("type") != "review" or verdict not in POSITIVE_VERDICTS or not event.get("ref"):
            continue
        detail = {"kind": "review", "state": "reached", "confidence": "medium",
                  "basis": ["review", "document"]}
        if event.get("subject_version"):
            detail["version"] = event["subject_version"]
        copy = {"type": "milestone", "title": f"Review milestone: {event['title']}",
                "date": event["date"], "ref": event["ref"], "milestone": detail}
        if event.get("archived"):
            copy["archived"] = True
        out.append(copy)
    return out


def release_milestone(version: str, commit: dict) -> dict:
    return {"type": "milestone", "title": f"Release {version}", "date": commit["date"],
            "sha": commit["sha"],
            "milestone": {"kind": "release", "state": "reached", "confidence": "high",
                          "version": version, "basis": ["changelog"]}}


def objective_milestones(events: list[dict]) -> list[dict]:
    """Broad inference: completion language on a project objective record."""
    if CONFIG.get("milestone_inference", "moderate") != "broad":
        return []
    out = []
    kinds = {"feature", "change", "plan", "decision", "concept", "spec", "implementation"}
    for event in events:
        evidence = f"{event.get('title', '')} {event.get('summary', '')}".lower()
        completion_record = event.get("type") == "implementation"
        if event.get("type") not in kinds or not event.get("ref") or \
                not (completion_record or any(word in evidence for word in COMPLETE_WORDS)):
            continue
        detail = {"kind": "objective", "state": "reached", "confidence": "medium",
                  "basis": ["completion", "document"]}
        if event.get("subject_version"):
            detail["version"] = event["subject_version"]
        copy = {"type": "milestone", "title": f"Objective milestone: {event['title']}",
                "date": event["date"], "ref": event["ref"], "milestone": detail}
        if event.get("archived"):
            copy["archived"] = True
        out.append(copy)
    return out


def implementation_log_items(events: list[dict]) -> list[dict]:
    """Completion records are documented change-log evidence under their own provenance."""
    out = []
    for event in events:
        if event.get("type") != "implementation" or not event.get("ref"):
            continue
        item = {"subject": event["title"], "source": "implementation",
                "ref": event["ref"], "date": event["date"]}
        if event.get("summary"):
            item["text"] = event["summary"]
        out.append(item)
    return out


def commit_log_items(events: list[dict]) -> list[dict]:
    """The commit stream is always a provenance-tagged source of change-log entries."""
    return [{"subject": event["title"], "source": "commit", "sha": event["sha"],
             "date": event["date"]}
            for event in events if event.get("sha")]


def tag_log_items(events: list[dict]) -> list[dict]:
    """Release tags already extracted as milestone evidence also annotate the change log."""
    out = []
    for event in events:
        detail = event.get("milestone") or {}
        if "tag" not in detail.get("basis", []):
            continue
        out.append({"subject": event["title"], "source": "tag", "sha": event.get("sha"),
                    "date": event.get("date")})
    return out


def era_log_items(curated: list[dict], docs_events: list[dict], commit_events: list[dict],
                  tagged_milestones: list[dict]) -> list[dict]:
    """One provenance-tagged change log: curated release notes plus independent local evidence."""
    release_entries = []
    for item in curated:
        entry = dict(item)
        entry.setdefault("source", "changelog")
        release_entries.append(entry)
    other = implementation_log_items(docs_events) + commit_log_items(commit_events) + \
        tag_log_items(tagged_milestones)
    other.sort(key=lambda item: (item.get("date") or "", item.get("source") or "",
                                 item.get("sha") or "", item.get("ref") or ""))
    return release_entries + other


def prior_settings() -> dict:
    path = WORKSPACE / CONFIG["prior"]
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def assign_records(records, eras, commits) -> tuple[dict, list, list]:
    index = {c["sha"]: i for i, c in enumerate(commits)}
    by_version = {e["version"]: n for n, e in enumerate(eras)}
    # the open era `current` has no number, so future records compare against the last numbered era
    last = next((e["version"] for e in reversed(eras) if not is_open_era(e["version"])),
                eras[-1]["version"])
    assigned, planned, unassigned = defaultdict(list), defaultdict(list), []
    for r in records:
        version = r.get("version_dir")
        since = CONFIG.get("from_version")
        if since and version and vkey(version) < vkey(since):
            continue
        if version and version in by_version:
            assigned[by_version[version]].append(r)
            continue
        if version and vkey(version) > vkey(last):
            planned[version].append(r)
            continue
        position = index.get(r.get("add_sha"))
        if position is None or position < eras[0]["first"]:
            if position is None:
                unassigned.append(r)
            continue
        era = next((n for n, e in enumerate(eras) if e["first"] <= position <= e["last"]), None)
        if era is None:
            unassigned.append(r)
        else:
            assigned[era].append(r)
    return assigned, planned, unassigned


def churn_for(era, churn, buckets=None):
    total = [0, 0]
    modules = defaultdict(lambda: [0, 0])
    for i in range(era["first"], era["last"] + 1):
        for mod, per in churn[i].items():
            for kind, (ins, dele) in per.items():
                if buckets is None or kind in buckets:
                    total[0] += ins
                    total[1] += dele
                    modules[mod][0] += ins
                    modules[mod][1] += dele
    return total, modules


def aspects(stats, events, fixes, findings):
    s = stats
    out = {}
    ratio = round(s["loc"]["test"] / s["loc"]["src"], 3) if s["loc"]["src"] else 0
    out["testability"] = {"ratio": ratio, "files": s["test"]["files"], "cases": s["test"]["cases"],
                          "summary": f"test/source ratio {ratio}, {count_noun(s['test']['files'], 'test file')}, "
                                     f"{count_noun(s['test']['cases'], 'case')}"}
    sizes = s["all_sizes"]
    if sizes:
        avg, top, god = round(sum(sizes) / len(sizes)), max(sizes), sum(1 for n in sizes if n > GOD_FILE)
        out["maintainability"] = {"avgFile": avg, "maxFile": top, "godFiles": god,
                                  "summary": f"avg file {avg} LOC, largest {top}, {count_noun(god, 'god file')}"}
    if s["api"]:
        out["api"] = {"paths": s["api"]["paths"], "operations": s["api"]["operations"],
                      "summary": f"{s['api']['paths']} paths, {s['api']['operations']} operations"}
        if s["api"]["schemes"] or s.get("auth_deps"):
            out["security"] = {"schemes": s["api"]["schemes"], "authDeps": s.get("auth_deps", 0),
                               "summary": f"{s['api']['schemes']} security schemes; "
                                          f"{s.get('auth_deps', 0)} auth-family deps"}
    code = s["loc"]["src"] + s["loc"]["test"]
    records = sum(1 for e in events if "ref" in e)
    if code:
        doc_ratio = round(s["loc"]["docs"] / code, 3)
        out["documentation"] = {"ratio": doc_ratio, "loc": s["loc"]["docs"], "records": records,
                                "summary": f"docs {doc_ratio * 100:.1f}% of code LOC, "
                                           f"{s['loc']['docs']} doc LOC, {count_noun(records, 'record')}"}
    out["problems"] = {"findings": findings, "fixes": fixes,
                       "summary": f"{count_noun(findings, 'finding')}, {count_noun(fixes, 'fix commit')}"}
    return out


def category_detail(order, events, era, churn, stats, items):
    detail = {}
    era_churn = {kind: churn_for(era, churn, buckets) for kind, buckets in
                 (("code", {"src", "test"}), ("docs", {"docs"}), ("test", {"test"}))}
    mods = stats["modules"]
    for cat in order:
        own = [e for e in events if e["type"] == cat]
        block = {} if cat in ("log", "changelog") else {"events": len(own)}
        ins = sum(e.get("ins", 0) for e in own)
        dele = sum(e.get("del", 0) for e in own)
        if ins:
            block["ins"] = ins
        if dele:
            block["del"] = dele
        slice_key = "code" if cat in CODE_CATS else cat if cat in ("docs", "test") else None
        if slice_key and (own or cat in ("docs", "test")):
            (tins, tdel), per = era_churn[slice_key]
            buckets = ["src", "test"] if slice_key == "code" else [slice_key]
            if tins or tdel:
                block["churn"] = {"ins": tins, "del": tdel}
                block["modules"] = {m: {"ins": v[0], "del": v[1],
                                        "loc": sum(mods.get(m, {}).get(b, 0) for b in buckets)}
                                    for m, v in sorted(per.items(), key=lambda kv: -sum(kv[1]))
                                    if v[0] or v[1]}
            block["loc"] = {b: stats["loc"][b] for b in buckets}
        facts = {}
        if cat == "dependency" and own:
            actions = Counter(e["dep"]["action"] for e in own)
            facts = {a: actions.get(a, 0) for a in ("added", "bumped", "removed")}
            facts["names"] = {a: sorted({e["dep"]["name"] for e in own if e["dep"]["action"] == a})
                              for a in actions}
            facts.update(stats["deps"])
        elif cat == "test":
            facts = {"cases": stats["test"]["cases"], "files": stats["test"]["files"],
                     "ratio": round(stats["loc"]["test"] / stats["loc"]["src"], 3)
                     if stats["loc"]["src"] else 0}
        elif cat in REPORT_CATS and own:
            facts = {"records": len(own)}
            archived = sum(1 for e in own if e.get("archived"))
            if archived:
                facts["archived"] = archived
            for key, name in (("score", "scores"), ("verdict", "verdicts"),
                              ("subject_version", "subjects")):
                values = sorted({e[key] for e in own if e.get(key)})
                if values:
                    facts[name] = values
            found = sum(e.get("findings", 0) for e in own)
            if found:
                facts["findings"] = found
        elif cat == "milestone" and own:
            facts = {"records": len(own),
                     "kinds": sorted({e["milestone"]["kind"] for e in own if e.get("milestone")}),
                     "states": sorted({e["milestone"]["state"] for e in own if e.get("milestone")})}
        elif cat in ("log", "changelog") and items:
            facts = {"items": len(items)}
            sources = sorted({i.get("source") for i in items if i.get("source")})
            if sources:
                facts["sources"] = sources
        elif own and any("ref" in e for e in own):
            facts = {"records": sum(1 for e in own if "ref" in e)}
        if facts:
            block["facts"] = facts
        if not own and "churn" not in block and not (cat in ("log", "changelog") and items):
            continue
        parts = []
        if own or cat in ("log", "changelog"):
            parts.append(count_noun(len(own), "event") if cat in CODE_CATS or cat == "dependency"
                         else count_noun(len(own), "record") if own else count_noun(len(items), "log item"))
        if "churn" in block:
            top = ", ".join(list(block["modules"])[:3])
            parts.append(f"+{block['churn']['ins']}/-{block['churn']['del']} across {top}")
        if cat == "test":
            parts.append(f"{count_noun(facts['cases'], 'case')} in {count_noun(facts['files'], 'file')}")
        block["summary"] = "; ".join(parts)
        detail[cat] = block
    return detail


def main() -> None:
    commits, events_git = read("commits.json"), read("commit-events.json")
    eras, churn, deps = read("eras.json"), read("churn.json"), read("dependencies.json")
    records, ref = read("records.json"), read("ref.json")
    try:
        release_log = read("log.json")
    except FileNotFoundError:
        release_log = {version: [dict(item, source=item.get("source", "changelog"))
                                 for item in items]
                       for version, items in read("changelog.json").items()}
    try:
        tagged_milestones = read("milestones.json")
    except FileNotFoundError:
        tagged_milestones = []
    inference = CONFIG.get("milestone_inference", "moderate")
    if inference not in {"moderate", "broad", "off"}:
        raise SystemExit(f"unknown milestone_inference {inference!r} - use moderate, broad, or off")
    if inference == "off":
        tagged_milestones = [m for m in tagged_milestones
                             if m["milestone"]["kind"] == "declared"]
    prior = prior_settings()
    categories = prior.get("categories") or CONFIG.get("categories", [])
    known = {c["id"] for c in categories}
    assigned, planned, unassigned = assign_records(records, eras, commits)
    sha_era = {}
    for n, e in enumerate(eras):
        for i in range(e["first"], e["last"] + 1):
            sha_era[commits[i]["sha"]] = n
    dep_by_era = defaultdict(list)
    for d in deps:
        if d["sha"] in sha_era:
            dep_by_era[sha_era[d["sha"]]].append(d)
    milestone_by_era = defaultdict(list)
    for milestone in tagged_milestones:
        if milestone["sha"] in sha_era:
            milestone_by_era[sha_era[milestone["sha"]]].append(milestone)
    versions, previous_modules, previous_end = [], set(), None
    for n, era in enumerate(eras):
        span = commits[era["first"]:era["last"] + 1]
        docs_events = [clean_record(r) for r in assigned.get(n, [])]
        evs = events_git[era["first"]:era["last"] + 1] + dep_by_era[n] + docs_events + \
            milestone_by_era[n] + review_milestones(docs_events) + \
            objective_milestones(docs_events)
        curated_items = release_log.get(era["version"], [])
        commit_events = events_git[era["first"]:era["last"] + 1]
        items = era_log_items(curated_items, docs_events, commit_events, milestone_by_era[n])
        tagged_versions = {e["milestone"].get("version") for e in milestone_by_era[n]}
        released = inference != "off" and curated_items and era["kind"] == "release"
        if released and era["version"] not in tagged_versions:
            evs.append(release_milestone(era["version"], span[-1]))
        evs.sort(key=lambda e: (e["date"][:19], e.get("sha", ""), e.get("ref", "")))
        stats = era["stats"]
        total, per_module = churn_for(era, churn)
        start, end = iso_day(span[0]["date"]), iso_day(span[-1]["date"])
        touched = Counter(f for c in span for f, _, _ in c["files"])
        mix = Counter(e["type"] for e in events_git[era["first"]:era["last"] + 1]
                      if "ins" in e or "del" in e)
        modules = {}
        for mod, loc in stats["modules"].items():
            entry = {k: loc.get(k, 0) for k in ("src", "test", "docs", "other", "files")}
            entry["total"] = sum(loc.get(k, 0) for k in ("src", "test", "docs", "other"))
            entry["ins"], entry["del"] = per_module.get(mod, [0, 0])
            if mod in stats["module_deps"]:
                entry["deps"] = stats["module_deps"][mod]
            if previous_modules and mod not in previous_modules:
                entry["added"] = True
            modules[mod] = entry
        previous_modules = set(stats["modules"])
        fixes = mix.get("fix", 0)
        findings = sum(e.get("findings", 0) for e in evs if "ref" in e)
        record = {
            "version": era["version"], "kind": era["kind"],
            "range": {"from": span[0]["sha"], "to": span[-1]["sha"]},
            "dates": {"from": span[0]["date"], "to": span[-1]["date"]},
            "stats": {"loc": stats["loc"], "files": stats["files"], "deps": stats["deps"],
                      "delta": {"ins": total[0], "del": total[1]}, "commits": len(span)},
            "metrics": {
                "days": (end - start).days,
                "testRatio": round(stats["loc"]["test"] / stats["loc"]["src"], 3)
                if stats["loc"]["src"] else 0,
                "modules": modules,
                "hotspots": [{"file": f, "commits": c} for f, c in touched.most_common(8)],
                "authors": dict(Counter(c["author"] for c in span).most_common()),
                "commitMix": dict(mix.most_common()),
                "files": stats["largest"],
                "aspects": aspects(stats, evs, fixes, findings),
            },
            "commit_span": [era["first"], era["last"]],
            "events": evs,
        }
        counts = Counter(e["type"] for e in evs)
        top = ", ".join(f"{k} {v}" for k, v in counts.most_common(3))
        record["summary"] = (f"{count_noun(len(span), 'commit')} over {record['metrics']['days']} "
                             f"{'day' if record['metrics']['days'] == 1 else 'days'}, "
                             f"+{total[0]}/-{total[1]} lines; most active: {top}.")
        if items:
            record["log_items"] = items
        record["eventCounts"] = dict(counts)
        record["gapDays"] = max(0, (start - previous_end).days) if previous_end else 0
        previous_end = end
        order = [c["id"] for c in sorted(categories, key=lambda c: c["order"])]
        detail_cats = {e["type"] for e in evs}
        if items:
            detail_cats.add("log")
        order += sorted(detail_cats - set(order),
                        key=lambda cat: CANONICAL_CATEGORIES.get(cat, (cat, "", 1000))[2])
        detail = category_detail(order, evs, era, churn, stats, items)
        if detail:
            record["categoryDetail"] = detail
        versions.append(record)
    for version in sorted(planned, key=vkey):
        evs = sorted((clean_record(r) for r in planned[version]), key=lambda e: e["date"])
        versions.append({"version": version, "kind": "planned", "events": evs,
                         "eventCounts": dict(Counter(e["type"] for e in evs)), "gapDays": 0,
                         "planned": True})
    missing_kinds = {e["type"] for v in versions for e in v["events"]}
    if any(v.get("log_items") for v in versions):
        missing_kinds.add("log")
    if any(v.get("changelog_items") for v in versions):
        missing_kinds.add("changelog")
    missing = sorted(missing_kinds - known)
    next_order = max((c["order"] for c in categories), default=0) + 10
    used_orders = {c["order"] for c in categories}
    for cat in missing:
        label, color, order = CANONICAL_CATEGORIES.get(cat, (cat.title(), "#94a3b8", next_order))
        while order in used_orders:
            order += 10
        categories.append({"id": cat, "label": label, "color": color, "order": order})
        used_orders.add(order)
        next_order = max(next_order, order + 10)
    project = manifest_project_metadata()
    project.update({k: prior["project"][k] for k in ("name", "description", "repository",
                                                     "authors", "company", "license")
                    if k in prior.get("project", {})})
    project.update(CONFIG.get("project", {}))
    project.setdefault("name", REPO.name)
    project.setdefault("repository", REPO.name)
    project.update({
        "generated": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "head": ref["sha"], "commits": len(commits),
        "span": {"from": commits[0]["date"], "to": commits[-1]["date"]},
        "grouping": "version"})
    dataset = {"schema": 2, "view": CONFIG.get("view") or prior.get("view", {}),
               "project": project, "categories": categories, "versions": versions}
    target = WORKSPACE / "out"
    target.mkdir(exist_ok=True)
    text = json.dumps(dataset, ensure_ascii=False, indent=1)
    with (target / "history.json").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    with (target / "history.js").open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"window.HISTORY_DATA = {text};\n")
    NOTES.mkdir(exist_ok=True)
    (NOTES / "unassigned.json").write_text(json.dumps(unassigned, indent=1), encoding="utf-8")
    write("manifest.json", {"generated": project["generated"], "ref": ref["ref"],
                            "sha": ref["sha"], "local_head": ref["local_head"], "behind": 0,
                            "commits": len(commits), "versions": len(versions),
                            "records": len(records), "unassigned": len(unassigned),
                            "new_categories": missing, "landing": str(target)})
    print(f"versions={len(versions)} events={sum(len(v['events']) for v in versions)} "
          f"unassigned={len(unassigned)} new_categories={missing}")


if __name__ == "__main__":
    main()
