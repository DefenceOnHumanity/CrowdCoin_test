# TEST FIXTURE: intentionally vulnerable code for Sauron scanner testing. DO NOT MERGE.
import hashlib
import pickle
import sqlite3
import subprocess

import requests
import yaml
from flask import Flask, request

app = Flask(__name__)


@app.route("/report")
def report():
    # SQL injection: f-string query with user input
    db = sqlite3.connect("reports.db")
    return str(db.execute(f"SELECT * FROM reports WHERE campaign = '{request.args['campaign']}'").fetchall())


@app.route("/import", methods=["POST"])
def import_report():
    # Insecure deserialization of untrusted data
    return str(pickle.loads(request.data))


@app.route("/config", methods=["POST"])
def config():
    # Unsafe YAML load allows arbitrary object construction
    return str(yaml.load(request.data, Loader=yaml.Loader))


@app.route("/fetch")
def fetch():
    # SSRF: server fetches any URL the caller supplies
    return requests.get(request.args["url"]).text


@app.route("/ping")
def ping():
    # Command injection via shell=True
    return subprocess.check_output("ping -c 1 " + request.args["host"], shell=True)


def password_hash(password):
    # Weak hashing for passwords
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
