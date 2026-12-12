#!/usr/bin/env python3
"""Validate a history.json dataset against references/history-schema.md.

Usage: python3 validate-history.py <history.json> [-v]

Mechanical checks for the producer contract and the verification gate in
process/history-visualisation.md. Exits 0 on a clean dataset, 1 listing
every violation found.
"""

import json
import re
import sys

KINDS = {"release", "changelog", "developing", "planned", "era"}
OPEN_ERA = "current"
DATE_GROUPINGS = {"month", "quarter", "year", "gap"}
GROUPINGS = {"version"} | DATE_GROUPINGS
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
VIEW_KEYS = {"layout", "theme", "palette"}
MILESTONE_KINDS = {"release", "review", "objective", "declared"}
MILESTONE_STATES = {"reached", "planned"}
MILESTONE_CONFIDENCE = {"high", "medium"}
MILESTONE_BASIS = {"tag", "changelog", "document", "review", "completion"}
LOG_SOURCES = {"changelog", "commit", "implementation", "tag"}


def find_nulls(o, path):
    out = []
    if isinstance(o, dict):
        for k, v in o.items():
            if v is None:
                out.append(path + "." + str(k))
            else:
                out += find_nulls(v, path + "." + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += find_nulls(v, "%s[%d]" % (path, i))
    return out


def check(h, err):
    if not isinstance(h, dict):
        err.append("dataset is not a JSON object")
        return
    if not isinstance(h.get("schema"), int):
        err.append("schema: missing or not an integer")
    view = h.get("view")
    if view is not None:
        if not isinstance(view, dict):
            err.append("view: not an object")
        else:
            for k in view:
                if k not in VIEW_KEYS:
                    err.append("view: unknown key %r" % k)

    proj = h.get("project") or {}
    for f in ("name", "head", "commits", "span"):
        if f not in proj:
            err.append("project: missing %r" % f)
    grouping = proj.get("grouping")
    if grouping is not None and grouping not in GROUPINGS:
        err.append("project.grouping: unknown strategy %r" % grouping)

    cats = h.get("categories")
    if not isinstance(cats, list):
        err.append("categories: missing or not an array")
        cats = []
    ids = set()
    orders = set()
    for i, c in enumerate(cats):
        for f in ("id", "label", "color", "order"):
            if f not in c:
                err.append("categories[%d]: missing %r" % (i, f))
        if c.get("id") in ids:
            err.append("categories[%d]: duplicate id %r" % (i, c.get("id")))
        ids.add(c.get("id"))
        if "order" in c:
            if c["order"] in orders:
                err.append("categories[%d]: duplicate order %r" % (i, c["order"]))
            orders.add(c["order"])
        if "color" in c and not re.match(r"^#[0-9a-fA-F]{6}$", str(c["color"])):
            err.append("categories[%d]: bad color %r" % (i, c["color"]))

    vers = h.get("versions")
    if not isinstance(vers, list):
        err.append("versions: missing or not an array")
        vers = []

    seen_ver, prev_to = set(), None
    open_positions = []
    for vi, v in enumerate(vers):
        where = "versions[%d] %s" % (vi, v.get("version", "?"))
        if not isinstance(v.get("version"), str):
            err.append(where + ": version label missing")
        kind = v.get("kind")
        if kind not in KINDS:
            err.append(where + ": bad kind %r" % kind)
        if kind == "era" and grouping not in DATE_GROUPINGS:
            err.append(where + ": kind 'era' but project.grouping is %r" % grouping)
        if v.get("version") in seen_ver and not v.get("superseded"):
            err.append(where + ": duplicate version label not superseded")
        seen_ver.add(v.get("version"))
        if isinstance(v.get("version"), str) and v["version"].strip()                 and not re.search(r"\d", v["version"]):
            open_positions.append(vi)
            if kind != "developing":
                err.append(where + ": a label without digits is reserved for the open developing"
                                   " era, such as '%s'" % OPEN_ERA)

        stats = v.get("stats")
        metrics = v.get("metrics")
        if kind in ("release", "era", "developing"):
            if not stats:
                err.append(where + ": %s kind without stats" % kind)
            if stats and not metrics:
                err.append(where + ": stats present but metrics missing")
        if kind == "planned":
            if stats or v.get("dates"):
                err.append(where + ": planned record carries stats/dates")

        d = v.get("dates") or {}
        d_to = d.get("to")
        if prev_to and d.get("from") and "gapDays" in v:
            pass  # gapDays recompute is producer-side; presence checked only
        if d_to:
            prev_to = d_to

        counts = {}
        for e in v.get("events") or []:
            t = e.get("type")
            if t not in ids:
                err.append(where + ": event with unregistered type %r" % t)
            if not e.get("sha") and not e.get("ref"):
                err.append(where + ": event without sha or ref: %r" %
                           str(e.get("title", ""))[:60])
            if "date" not in e:
                err.append(where + ": event without date")
            if t == "milestone":
                detail = e.get("milestone")
                if not isinstance(detail, dict):
                    err.append(where + ": milestone event without milestone detail")
                else:
                    if detail.get("kind") not in MILESTONE_KINDS:
                        err.append(where + ": bad milestone kind %r" % detail.get("kind"))
                    if detail.get("state") not in MILESTONE_STATES:
                        err.append(where + ": bad milestone state %r" % detail.get("state"))
                    if detail.get("confidence") not in MILESTONE_CONFIDENCE:
                        err.append(where + ": bad milestone confidence %r" %
                                   detail.get("confidence"))
                    basis = detail.get("basis")
                    if not isinstance(basis, list) or not basis or \
                            any(b not in MILESTONE_BASIS for b in basis):
                        err.append(where + ": bad milestone basis %r" % basis)
            elif "milestone" in e:
                err.append(where + ": milestone detail on non-milestone event type %r" % t)
            counts[t] = counts.get(t, 0) + 1
        for li, item in enumerate(v.get("log_items") or []):
            lw = where + ": log_items[%d]" % li
            if not isinstance(item, dict):
                err.append(lw + " not an object")
                continue
            if not item.get("subject"):
                err.append(lw + " missing subject")
            if item.get("source") not in LOG_SOURCES:
                err.append(lw + " bad source %r" % item.get("source"))
            if not item.get("sha") and not item.get("ref"):
                err.append(lw + " without sha or ref")
        ec = v.get("eventCounts")
        if ec is not None and ec != counts:
            err.append(where + ": eventCounts %s != actual %s" % (ec, counts))
        if isinstance(ec, dict):
            for k in ec:
                if k not in ids:
                    err.append(where + ": eventCounts key %r not in registry" % k)

        cd = v.get("categoryDetail")
        if cd is not None:
            if not isinstance(cd, dict):
                err.append(where + ": categoryDetail not an object")
            else:
                delta = ((stats or {}).get("delta") or {})
                for k, blk in cd.items():
                    if k not in ids:
                        err.append(where + ": categoryDetail key %r not in registry" % k)
                    if not isinstance(blk, dict):
                        err.append(where + ": categoryDetail.%s not an object" % k)
                        continue
                    ev_n = blk.get("events")
                    if ev_n is not None and ev_n != counts.get(k, 0):
                        err.append(where + ": categoryDetail.%s.events=%s, actual %s"
                                   % (k, ev_n, counts.get(k, 0)))
                    ch = blk.get("churn")
                    if isinstance(ch, dict):
                        if delta.get("ins") is not None and \
                           (ch.get("ins") or 0) > delta["ins"]:
                            err.append(where + ": categoryDetail.%s.churn.ins %s > era delta %s"
                                       % (k, ch.get("ins"), delta["ins"]))

    if any((v.get("changelog_items") or []) for v in vers if isinstance(v, dict)) \
            and "changelog" not in ids:
        err.append("changelog_items present but 'changelog' is not in the registry"
                   " - the interface draws changelog satellites from that entry")
    if any((v.get("log_items") or []) for v in vers if isinstance(v, dict)) \
            and "log" not in ids:
        err.append("log_items present but 'log' is not in the registry"
                   " - the interface draws log satellites from that entry")

    if len(open_positions) > 1:
        err.append("%d versions carry a label without digits - only one open era is allowed"
                   % len(open_positions))
    elif open_positions:
        trailing = [v for v in vers[open_positions[0] + 1:]
                    if isinstance(v, dict) and v.get("kind") != "planned"]
        if trailing:
            err.append("the open era must be the last version before planned records")

    err += ["null value at " + p for p in find_nulls(h, "$")]


def main(argv):
    if len(argv) < 2:
        print(__doc__.strip())
        return 2
    errors = []
    try:
        h = json.loads(open(argv[1], encoding="utf-8").read())
    except Exception as e:
        print("FAIL: cannot parse %s: %s" % (argv[1], e))
        return 1
    check(h, errors)
    if errors:
        print("FAIL: %d violation(s) in %s" % (len(errors), argv[1]))
        for e in errors:
            print("  - " + e)
        return 1
    print("OK: %s validates (schema %s, %d versions, %d categories)" % (
        argv[1], h.get("schema"), len(h.get("versions") or []),
        len(h.get("categories") or [])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
