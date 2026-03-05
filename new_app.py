import pickle
import hashlib
from flask import Flask, request, redirect

app = Flask(__name__)

# Weak password hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

@app.route("/save", methods=["POST"])
def save_data():
    user_data = request.form.get("data")

    # Insecure Deserialization vulnerability
    obj = pickle.loads(user_data.encode())

    return "Data processed"

@app.route("/redirect")
def redirect_user():
    url = request.args.get("url")

    # Open Redirect vulnerability
    return redirect(url)

@app.route("/profile")
def profile():
    username = request.args.get("username")

    # Reflected XSS vulnerability
    return f"<h1>Welcome {username}</h1>"

@app.route("/hash", methods=["POST"])
def hash_example():
    password = request.form.get("password")

    # Weak hashing algorithm
    hashed = hash_password(password)

    return f"Hashed password: {hashed}"

if __name__ == "__main__":
    app.run()