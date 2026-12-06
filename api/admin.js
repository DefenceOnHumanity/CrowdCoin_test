// TEST FIXTURE: intentionally vulnerable code for Sauron scanner testing. DO NOT MERGE.
const { exec } = require("child_process");
const fs = require("fs");
const path = require("path");
const mysql = require("mysql");
const express = require("express");

const router = express.Router();
const db = mysql.createConnection({ host: "localhost", user: "root", password: "root", database: "crowdcoin" });

// SQL injection: user input concatenated into the query
router.get("/campaigns", (req, res) => {
  db.query("SELECT * FROM campaigns WHERE owner = '" + req.query.owner + "'", (err, rows) => res.json(rows));
});

// Command injection: user input passed to a shell
router.post("/backup", (req, res) => {
  exec("tar -czf /tmp/backup.tgz " + req.body.dir, (err, out) => res.send(out));
});

// Code injection: eval on request data
router.post("/calc", (req, res) => {
  res.send(String(eval(req.body.expression)));
});

// Path traversal: unsanitised file path
router.get("/download", (req, res) => {
  res.sendFile(path.join(__dirname, "../exports", req.query.file));
});

// Open redirect
router.get("/go", (req, res) => res.redirect(req.query.url));

// Reflected XSS
router.get("/hello", (req, res) => res.send("<h1>Hello " + req.query.name + "</h1>"));

module.exports = router;
