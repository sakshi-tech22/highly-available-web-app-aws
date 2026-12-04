from flask import Flask, jsonify
import socket
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Cloud Project</title>
    </head>
    <body>
        <h1>Welcome to My Cloud Project!</h1>
        <h2>Highly Available Web Application on AWS</h2>
        <p>My first Cloud and DevOps project is under development.</p>
        <p>Built with Python and Flask.</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
