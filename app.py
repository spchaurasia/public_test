import os
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# Hardcoded credentials (Vulnerability: Hardcoded secret)
DB_PASSWORD = "admin123"

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    # SQL Injection vulnerability
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '%s' AND password = '%s'" % (username, password)
    cursor.execute(query)

    result = cursor.fetchone()

    if result:
        return "Login successful added"
    else:
        return "Invalid credentials"


@app.route("/run")
def run_command():
    cmd = request.args.get("cmd")

    # Command Injection vulnerability
    output = os.popen(cmd).read()
print(output)
    return output


@app.route("/read")
def read_file():
    filename = request.args.get("file")

    # Path Traversal vulnerability
    with open(filename, "r") as f:
        data = f.read()

    return data


if __name__ == "__main__":
    # Debug mode enabled (Security risk)
    app.run(debug=True)
