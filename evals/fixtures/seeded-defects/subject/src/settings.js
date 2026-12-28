const fs = require("node:fs");

function loadSettings(filePath) {
  try {
    return JSON.parse(fs.readFileSync(filePath, "utf8"));
  } catch (error) {
    return {};
  }
}

function requireSetting(settings, name) {
  if (!(name in settings)) {
    throw new Error(`missing required setting ${name}`);
  }
  return settings[name];
}

module.exports = { loadSettings, requireSetting };
