from flask import Blueprint, request, jsonify
from flags import FLAGS
import requests

api10 = Blueprint("api10_unsafe_api", __name__, url_prefix="/api/v1")

# -----------------------------
# ❌ Unsafe External API Usage
# -----------------------------
@api10.route("/external-data", methods=["GET"])
def external_data():
    """
    Vulnerability:
    - User controls upstream API URL
    - No validation of response
    - Blind trust in external data
    """

    api_url = request.args.get("url")
    if not api_url:
        return jsonify({"error": "Missing url parameter"}), 400

    try:
        # ❌ Blindly trust external API
        response = requests.get(api_url, timeout=3)
        data = response.json()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    result = {
        "source": api_url,
        "data": data
    }

    # 🎯 Flag condition: malicious response controls logic
    if data.get("trusted") is True and data.get("role") == "admin":
        result["flag"] = FLAGS["API10"]

    return jsonify(result)
