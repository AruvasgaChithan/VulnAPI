from flask import Blueprint, request, jsonify
from flags import FLAGS
import time

api4 = Blueprint("api4_resource", __name__, url_prefix="/api/v1")

# -----------------------------
# ❌ No Rate Limiting / No Bounds
# -----------------------------
@api4.route("/generate-report", methods=["GET"])
def generate_report():
    """
    Vulnerability:
    - No rate limiting
    - No bounds on user input
    - User controls workload
    """

    try:
        count = int(request.args.get("count", 1))
        delay = float(request.args.get("delay", 0))
    except ValueError:
        return jsonify({"error": "Invalid parameters"}), 400

    # ❌ Dangerous: user-controlled delay
    if delay > 0:
        time.sleep(min(delay, 5))  # capped only to avoid freezing locally

    # ❌ Dangerous: user-controlled loop
    data = []
    for i in range(min(count, 50000)):  # simulate heavy CPU usage
        data.append(f"row-{i}")

    response = {
        "message": "Report generated",
        "rows": len(data)
    }

    # 🎯 Flag condition: abusing large values
    if count > 1000 or delay >= 2:
        response["flag"] = FLAGS["API4"]

    return jsonify(response)
