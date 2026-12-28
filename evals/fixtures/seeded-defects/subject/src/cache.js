const entries = new Map();

function remember(key, value) {
  entries.set(key, { value, writtenAt: Date.now() });
}

function read(key) {
  const row = entries.get(key);
  return row && row.value;
}

function size() {
  return entries.size;
}

module.exports = { remember, read, size };
