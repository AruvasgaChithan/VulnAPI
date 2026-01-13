from flask import Blueprint, jsonify, request
from flags import FLAGS


api1 = Blueprint("api1_bola", __name__, url_prefix="/api/v1")

# Fake in-memory "database"
USERS = {
    1: {"id": 1, "username": "alice", "role": "user"},
    2: {"id": 2, "username": "bob", "role": "admin"},
    3: {"id": 3, "username": "charlie", "role": "user"},
}

@api1.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """
    ❌ Vulnerability: Broken Object Level Authorization (BOLA)
    The API does NOT verify whether the requester
    is allowed to access this user object.
    """

    user = USERS.get(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    response = {
        "user": user
    }

    # 🎯 Flag condition: accessing any user other than ID=1
    # (Assume attacker is logged in as user 1)
    if user_id != 1:
        response["flag"] = FLAGS["API1"]

    return jsonify(response)

