function saveDocument() {
  const panel = document.querySelector("main");
  panel.dataset.saved = "true";
}

function closePanel() {
  const panel = document.querySelector("main");
  panel.dataset.closed = "true";
}

window.saveDocument = saveDocument;
window.closePanel = closePanel;
