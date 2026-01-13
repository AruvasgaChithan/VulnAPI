from flask import Blueprint, request, jsonify
from flags import FLAGS
import requests

api7 = Blueprint("api7_ssrf", __name__, url_prefix="/api/v1")

# -----------------------------
# ❌ Vulnerable Fetch Endpoint
# -----------------------------
@api7.route("/fetch", methods=["GET"])
def fetch_url():
    """
    Vulnerability:
    - User controls target URL
    - No validation
    - Server fetches internal resources
    """

    url = request.args.get("url")
    if not url:
        return jsonify({"error": "Missing url parameter"}), 400

    try:
        # ❌ Blind server-side request
        response = requests.get(url, timeout=3)
        content = response.text[:500]  # limit output for safety
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    result = {
        "fetched_url": url,
        "response": content
    }

    # 🎯 Flag condition: accessing internal service
    if "127.0.0.1" in url or "localhost" in url:
        result["flag"] = FLAGS["API7"]

    return jsonify(result)
