import os, socket
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify(message=os.getenv("APP_MESSAGE", "Hello from AI-200"),
                   version=os.getenv("APP_VERSION", "v1"),
                   host=socket.gethostname(),
                   secret_configured=bool(os.getenv("API_KEY")))

@app.get("/health")
def health():
    return {"status": "ok"} 

# trigger test Fri, Nov 27, 2026 11:42:10 AM
