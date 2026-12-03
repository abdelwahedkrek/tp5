import os
from flask import Flask, jsonify

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
PAYMENT_API_KEY = os.environ["PAYMENT_API_KEY"]


@app.get("/")
def index():
    return jsonify(
        message="Application TP5",
        api_key_configuree=bool(PAYMENT_API_KEY)
    )


@app.get("/health")
def health():
    return jsonify(status="ok")

