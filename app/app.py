import os
import time
import psutil
from flask import Flask, jsonify

app = Flask(__name__)
start_time = time.time()

APP_PORT = int(os.getenv("APP_PORT", 5001))
APP_ENV = os.getenv("APP_ENV", "dev")

@app.route("/health")
def health():
    return jsonify(status="ok", env=APP_ENV), 200

@app.route("/metrics")
def metrics():
    uptime = time.time() - start_time
    return jsonify(
        uptime_seconds=int(uptime),
        cpu_percent=psutil.cpu_percent(),
        memory_mb=int(psutil.virtual_memory().used / 1024 / 1024)
    )

if __name__ == "__main__":
    print("Starting application...")
    app.run(host="0.0.0.0", port=APP_PORT)