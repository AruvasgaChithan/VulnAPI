from flask import Blueprint, request, jsonify
from flags import FLAGS
import os

api8 = Blueprint("api8_misconfig", __name__, url_prefix="/api/v1")

# -----------------------------
# ❌ Leaky Config Endpoint
# -----------------------------
@api8.route("/config", methods=["GET"])
def get_config():
    """
    Vulnerability:
    - Exposes internal configuration
    - Leaks secrets & environment info
    """
    config_dump = {
        "DEBUG": True,
        "ENV": "development",
        "SECRET_KEY": os.getenv("SECRET_KEY", "dev-secret-key"),
        "DATABASE_URL": "postgres://admin:admin@localhost:5432/app",
        "INTERNAL_SERVICE": "http://internal.service.local"
    }

    config_dump["flag"] = FLAGS["API8"]
    return jsonify(config_dump)


# -----------------------------
# ❌ Verbose Error Disclosure
# -----------------------------
@api8.route("/crash", methods=["GET"])
def crash():
    """
    Vulnerability:
    - Unhandled exception
    - Stack trace leaked when DEBUG=True
    """
    value = int(request.args.get("value"))  # crash if missing / invalid
    return jsonify({"result": 100 / value})
