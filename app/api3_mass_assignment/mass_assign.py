from flask import Blueprint, request, jsonify
from flags import FLAGS

api3 = Blueprint("api3_mass_assignment", __name__, url_prefix="/api/v1")

# Fake user profile (normally from DB)
USER_PROFILE = {
    "username": "alice",
    "email": "alice@example.com",
    "role": "user"   # 🔥 sensitive field
}

# -----------------------------
# ❌ Vulnerable Update Endpoint
# -----------------------------
@api3.route("/profile", methods=["PUT"])
def update_profile():
    """
    Vulnerability:
    - Accepts all fields from client
    - No allowlist
    - Sensitive fields can be overwritten
    """
    data = request.json or {}

    # ❌ Mass assignment vulnerability
    USER_PROFILE.update(data)

    return jsonify({
        "message": "Profile updated",
        "profile": USER_PROFILE
    })


# -----------------------------
# Admin-only Endpoint
# -----------------------------
@api3.route("/profile/admin", methods=["GET"])
def admin_profile():
    if USER_PROFILE.get("role") == "admin":
        return jsonify({
            "message": "Admin access granted",
            "flag": FLAGS["API3"]
        })

    return jsonify({"error": "Access denied"}), 403
