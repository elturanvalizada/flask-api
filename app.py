from flask import Flask, jsonify

app = Flask(__name__)

import os
from datetime import datetime

@app.route("/")
def home():
    return jsonify(message="Flask API is running!")

@app.route("/hello")
def hello():
    return jsonify(message="Hello from Flask on Render!")

@app.route("/version")
def version():
    return jsonify(
        deployed=True,
        time_utc=datetime.utcnow().isoformat() + "Z",
        git_sha=os.getenv("RENDER_GIT_COMMIT", "unknown"),
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050)

