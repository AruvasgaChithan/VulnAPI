from flask import Blueprint, request, jsonify
from flags import FLAGS

api6 = Blueprint("api6_business_logic", __name__, url_prefix="/api/v1")

# Simulated order database
ORDERS = {}

# -----------------------------
# Create Order
# -----------------------------
@api6.route("/order/create", methods=["POST"])
def create_order():
    order_id = len(ORDERS) + 1
    ORDERS[order_id] = {
        "id": order_id,
        "item": request.json.get("item", "unknown"),
        "status": "created"
    }

    return jsonify({
        "message": "Order created",
        "order": ORDERS[order_id]
    })


# -----------------------------
# ❌ Broken Business Logic
# -----------------------------
@api6.route("/order/confirm", methods=["POST"])
def confirm_order():
    """
    Vulnerability:
    - No check if payment was made
    - Order can be confirmed directly
    """
    order_id = request.json.get("order_id")

    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404

    # ❌ Missing state validation
    order["status"] = "confirmed"

    response = {
        "message": "Order confirmed",
        "order": order
    }

    # 🎯 Flag condition: confirm without payment
    response["flag"] = FLAGS["API6"]

    return jsonify(response)
