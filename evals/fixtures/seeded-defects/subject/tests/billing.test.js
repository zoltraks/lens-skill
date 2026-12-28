const test = require("node:test");
const assert = require("node:assert/strict");
const { formatCents } = require("../src/billing");

test("formatCents renders a positive cent total", () => {
  assert.equal(formatCents(1234), "12.34");
});
