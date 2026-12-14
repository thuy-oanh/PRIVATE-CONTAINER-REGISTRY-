import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify(
        message="Hello Oanh from Private Registry demo",
        version=os.getenv("APP_VERSION", "dev"),
        host=socket.gethostname(),
    )


@app.route("/health")
def health():
    return "ok"
