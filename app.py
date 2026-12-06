
import os
import socket
from datetime import datetime, timezone

import pymysql
from flask import Flask, jsonify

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
        <p>Built with Python, Flask, Docker and AWS.</p>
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


@app.route("/db-health")
def db_health():
    try:
        connection = pymysql.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"],
            connect_timeout=5
        )

        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        connection.close()

        return jsonify({"database": "connected"}), 200

    except Exception:
        return jsonify({"database": "unavailable"}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
