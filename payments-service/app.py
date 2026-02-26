from flask import Flask, jsonify, request
import time
import random

app = Flask(__name__)

SERVICE_VERSION = "v2"

@app.route("/health")
def health():
    return {"status": "UP"}

@app.route("/version")
def version():
    return {"service": "payments", "version": SERVICE_VERSION}

@app.route("/pay", methods=["POST"])
def pay():
    data = request.json
    amount = data.get("amount", 0)

    # simulate processing time
    time.sleep(random.uniform(0.2, 0.8))

    return jsonify({
        "message": "Payment processed",
        "amount": amount,
        "currency": "INR",
        "status": "SUCCESS",
        "service_version": SERVICE_VERSION
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
