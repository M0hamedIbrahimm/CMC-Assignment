import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    product_id = data["product_id"]

    res = requests.get(f"http://product-service:5001/products/{product_id}")

    if res.status_code != 200:
        return jsonify({"error": "invalid product"}), 400

    product = res.json()

    return jsonify({
        "message": "Order created",
        "product": product["name"]
    })

app.run(host="0.0.0.0", port=5002)