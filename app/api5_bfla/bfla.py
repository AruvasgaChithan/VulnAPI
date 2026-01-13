from flask import Blueprint, request, jsonify
from flags import FLAGS

api5 = Blueprint("api5_bfla", __name__, url_prefix="/api/v1")

# Fake auth context
def get_current_user():
    """
    Simulates authentication.
    User identity comes from header (❌ insecure).
    """
    return request.headers.get("X-User", "alice")  # default normal user


# -----------------------------
# ❌ Admin-only Function (Broken)
# -----------------------------
@api5.route("/admin/delete-user", methods=["POST"])
def delete_user():
    """
    Vulnerability:
    - No role/permission check
    - Any authenticated user can call this
    """

    target = request.json.get("user", "unknown")
    current_user = get_current_user()

    # ❌ Missing authorization check
    response = {
        "message": f"User '{target}' deleted by '{current_user}'"
    }

    # 🎯 Flag condition: normal user calling admin function
    if current_user != "admin":
        response["flag"] = FLAGS["API5"]

    return jsonify(response)
