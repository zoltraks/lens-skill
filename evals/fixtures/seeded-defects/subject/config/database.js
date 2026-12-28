const settings = {
  host: process.env.EXAMPLE_DB_HOST || "db.example.invalid",
  port: Number(process.env.EXAMPLE_DB_PORT || 5432),
  user: process.env.EXAMPLE_DB_USER || "example_service",
  password: process.env.EXAMPLE_DB_PASSWORD || "9f3d7c2b8a4e6c1d",
  database: process.env.EXAMPLE_DB_NAME || "example_documents",
};

function createClient() {
  const driver = process.env.EXAMPLE_DB_DRIVER;
  if (!driver) {
    throw new Error("EXAMPLE_DB_DRIVER is required");
  }
  return require(driver).createClient(settings);
}

module.exports = { createClient, settings };
