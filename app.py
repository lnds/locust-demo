from flask import Flask, jsonify, request
import time
import random

app = Flask(__name__)

BOOKS = [
    {"id": 1, "title": "The Pragmatic Programmer", "author": "Hunt & Thomas", "price": 45.00},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin", "price": 38.50},
    {"id": 3, "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "price": 52.00},
    {"id": 4, "title": "Site Reliability Engineering", "author": "Beyer, Jones, Petoff & Murphy", "price": 55.00},
    {"id": 5, "title": "Security Engineering", "author": "Ross Anderson", "price": 60.00},
]

USERS = {"user@test.com": "test123"}


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/books")
def list_books():
    time.sleep(random.uniform(0.01, 0.05))
    return jsonify(BOOKS)


@app.route("/books/search")
def search_books():
    q = request.args.get("q", "").lower()
    time.sleep(random.uniform(0.02, 0.08))
    results = [b for b in BOOKS if q in b["title"].lower() or q in b["author"].lower()]
    return jsonify(results)


@app.route("/books/<int:book_id>")
def get_book(book_id):
    time.sleep(random.uniform(0.01, 0.03))
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(book)


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("username", "")
    password = data.get("password", "")
    time.sleep(random.uniform(0.05, 0.15))
    if USERS.get(email) == password:
        return jsonify({"token": "fake-jwt-token", "user": email})
    return jsonify({"error": "invalid credentials"}), 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
