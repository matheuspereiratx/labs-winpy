# Sample collection check. Checks one selfie for liveness with the service on port 8093.
import base64
import os

import requests
from flask import Flask, jsonify, request, send_from_directory

HERE = os.path.dirname(os.path.abspath(__file__))
SERVICE = os.getenv("FACE_SDK_URL", "http://127.0.0.1:8093")

app = Flask(__name__)


@app.get("/")
def home():
    return send_from_directory(os.path.join(HERE, "frontend"), "index.html")


@app.get("/<path:name>")
def assets(name):
    return send_from_directory(os.path.join(HERE, "frontend"), name)


@app.post("/api/verify")
def verify():
    f = request.files.get("image")
    if f is None:
        return jsonify(error="no image"), 400

    b64 = base64.b64encode(f.read()).decode()
    data = requests.post(f"{SERVICE}/api/v1/liveness/detect", json={"image": b64}, timeout=30).json()
    if "pass" not in data:
        # error responses come back as {success, code, message, result}
        return jsonify(error=data.get("message", "liveness failed")), 422
    return jsonify(passed=data["pass"], score=data["score"])


if __name__ == "__main__":
    app.run(port=8000)
