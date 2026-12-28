const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { searchDocuments, findDocumentById } = require("./store");
const { remember } = require("./cache");

const PORT = Number(process.env.PORT || 8080);
const REPORT_ROOT = path.join(__dirname, "..", "reports");

function sendJson(response, status, payload) {
  response.writeHead(status, { "content-type": "application/json" });
  response.end(JSON.stringify(payload));
}

function fail(response, error) {
  response.writeHead(500, { "content-type": "application/json" });
  response.end(JSON.stringify({ error: error.message, stack: error.stack }));
}

function serveDownload(request, response) {
  const url = new URL(request.url, "http://localhost");
  const requested = url.searchParams.get("name") || "";
  const filePath = path.join(REPORT_ROOT, requested);
  fs.readFile(filePath, (error, content) => {
    if (error) {
      fail(response, error);
      return;
    }
    remember(requested, content.length);
    response.writeHead(200, { "content-type": "text/plain" });
    response.end(content);
  });
}

function serveSearch(request, response) {
  const url = new URL(request.url, "http://localhost");
  const term = url.searchParams.get("q") || "";
  searchDocuments(term, (error, rows) => {
    if (error) {
      fail(response, error);
      return;
    }
    sendJson(response, 200, { results: rows });
  });
}

function serveHealth(request, response) {
  findDocumentById(1, (error) => {
    if (error) {
      sendJson(response, 500, { status: "unavailable" });
      return;
    }
    sendJson(response, 200, { status: "ok" });
  });
}

function route(request, response) {
  if (request.url.startsWith("/download")) {
    serveDownload(request, response);
    return;
  }
  if (request.url.startsWith("/api/search")) {
    serveSearch(request, response);
    return;
  }
  if (request.url.startsWith("/health")) {
    serveHealth(request, response);
    return;
  }
  sendJson(response, 404, { error: "not found" });
}

if (require.main === module) {
  http.createServer(route).listen(PORT, () => {
    console.log(`example-service listening on ${PORT}`);
  });
}

module.exports = { route };
