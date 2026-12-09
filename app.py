import os
import socket
from datetime import datetime, timezone

import pymysql
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    page = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Cloud Project</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {{ font-family: Arial, sans-serif; text-align: center; margin: 60px 16px; }}
            strong {{ color: #0b6e4f; }}
        </style>
    </head>
    <body>
        <h1>Welcome to My Cloud Project!</h1>
        <h2>Highly Available Web Application on AWS</h2>
        <p>Built with Python, Flask, Docker and AWS.</p>
        <p>This request was answered by: <strong>{hostname}</strong></p>
    </body>
    </html>
    """
    return page.format(hostname=socket.gethostname())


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
