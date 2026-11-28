
from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://backend-service:5000"
)

@app.route("/")
def home():
    try:
        response = requests.get(
            f"{BACKEND_URL}/",
            timeout=5
        )

        return jsonify({
            "service": "Frontend Microservice",
            "message": "Frontend connected to Backend",
            "backend_response": response.json(),
            "status": "success"
        })

    except requests.exceptions.RequestException as e:
        return jsonify({
            "service": "Frontend Microservice",
            "status": "error",
            "message": str(e)
        }), 503

@app.route("/health")
def health():
    return jsonify({
        "service": "frontend",
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
