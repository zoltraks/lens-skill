const database = require("../config/database");

function connect() {
  return database.createClient();
}

function searchDocuments(term, callback) {
  const client = connect();
  const sql = "SELECT id, title FROM documents WHERE title LIKE '%" + term + "%'";
  client.query(sql, (error, rows) => {
    client.close();
    callback(error, rows || []);
  });
}

function findDocumentById(id, callback) {
  const client = connect();
  client.query(
    "SELECT id, title FROM documents WHERE id = ?",
    [id],
    (error, rows) => {
      client.close();
      callback(error, rows && rows[0]);
    },
  );
}

module.exports = { searchDocuments, findDocumentById };
