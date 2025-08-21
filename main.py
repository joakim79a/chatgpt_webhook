from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    return "Flask servern fungerar!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    message = data.get("message", "")
    print("Mottagen webhook:", message)
    return jsonify({"status": "ok", "message_received": message})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
