from flask import Blueprint, request, jsonify
from flags import FLAGS
import base64
import json

api2 = Blueprint("api2_auth", __name__, url_prefix="/api/v1")

USERS = {
    "alice": {"password": "password123", "role": "user"},
    "admin": {"password": "admin123", "role": "admin"},
}

def generate_token(username, role):
    payload = {
        "user": username,
        "role": role
    }
    token = base64.b64encode(json.dumps(payload).encode()).decode()
    return token


@api2.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")

    user = USERS.get(username)
    if not user or user["password"] != password:
        return jsonify({"error": "Invalid credentials"}), 401

    token = generate_token(username, user["role"])
    return jsonify({"token": token})


@api2.route("/admin", methods=["GET"])
def admin():
    auth = request.headers.get("Authorization")

    if not auth:
        return jsonify({"error": "Missing token"}), 401

    try:
        token = auth.split()[1]
        decoded = json.loads(base64.b64decode(token).decode())
    except Exception:
        return jsonify({"error": "Invalid token"}), 401

    if decoded.get("role") == "admin":
        return jsonify({
            "message": "Welcome Admin",
            "flag": FLAGS["API2"]
        })

    return jsonify({"error": "Access denied"}), 403
