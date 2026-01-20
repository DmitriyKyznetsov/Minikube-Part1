from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "version": os.getenv("APP_VERSION", "unknown"),
        "host": socket.gethostname()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
