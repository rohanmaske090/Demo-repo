from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return "Hello from Demo-repo!\n"


@app.get("/healthz")
def health():
    return jsonify(status="ok")
