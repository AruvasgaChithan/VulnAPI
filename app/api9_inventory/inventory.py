from flask import Blueprint, jsonify
from flags import FLAGS

api9 = Blueprint("api9_inventory", __name__, url_prefix="/api")

# -----------------------------
# ❌ Undocumented Inventory API
# -----------------------------
@api9.route("/inventory", methods=["GET"])
def api_inventory():
    """
    Vulnerability:
    - Exposes internal & deprecated endpoints
    - No authentication
    - Not documented publicly
    """
    inventory = {
        "version": "v1",
        "status": "deprecated",
        "endpoints": [
            "/api/v1/login",
            "/api/v1/profile",
            "/api/v1/admin/delete-user",
            "/api/v1/fetch",
            "/api/v1/config",
            "/api/internal/admin-debug"
        ]
    }

    return jsonify(inventory)


# -----------------------------
# ❌ Forgotten Internal Endpoint
# -----------------------------
@api9.route("/internal/admin-debug", methods=["GET"])
def admin_debug():
    """
    Vulnerability:
    - Internal endpoint exposed
    - No auth
    - Should never be public
    """
    return jsonify({
        "debug": "admin panel",
        "flag": FLAGS["API9"]
    })
