from flask import Flask, render_template, request, jsonify
import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

WEBHOOK_URL = os.getenv("WEBHOOK_URL")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form.get("text")
        image = request.files.get("image")

        if not WEBHOOK_URL:
            return jsonify({"error": "WEBHOOK_URL não configurado no .env"}), 500

        image_b64 = None
        if image:
            image_b64 = base64.b64encode(image.read()).decode("utf-8")

        payload = {
            "text": text,
            "image_base64": image_b64
        }

        try:
            r = requests.post(WEBHOOK_URL, json=payload)
            r.raise_for_status()
            return jsonify({"status": "sucesso", "response": r.text})
        except requests.exceptions.RequestException as e:
            return jsonify({"error": str(e)}), 500

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
