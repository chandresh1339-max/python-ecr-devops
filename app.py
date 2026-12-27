from flask import Flask, jsonify
import datetime
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Python DevOps Lab",
        "status": "Running",
        "hostname": socket.gethostname(),
        "timestamp": datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)