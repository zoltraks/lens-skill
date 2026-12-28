function invoiceTotal(items) {
  let total = 0;
  for (const item of items) {
    total += item.price * item.quantity;
  }
  return Math.floor(total * 100) / 100;
}

function formatCents(cents) {
  const whole = Math.floor(cents / 100);
  const remainder = String(cents % 100).padStart(2, "0");
  return `${whole}.${remainder}`;
}

module.exports = { invoiceTotal, formatCents };
