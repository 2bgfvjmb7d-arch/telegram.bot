import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
URL = os.environ["RENDER_EXTERNAL_URL"]

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        message = data["message"].get("text", "")

        if message == "/start":
            requests.post(
                f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                json={
                    "chat_id": chat_id,
                    "text": "أهلاً بك! البوت يعمل بنجاح 🤖"
                }
            )

    return "OK"

if __name__ == "__main__":
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/setWebhook",
        json={"url": URL + "/webhook"}
    )
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
