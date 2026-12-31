import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

def send_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["🏰 معلومات الحساب", "⚔️ الجيش"],
            ["🪙 جمع الموارد", "🪖 تدريب الجنود"],
            ["🏗️ تطوير المباني", "🤝 التبرع للحلف"],
            ["🎁 المكافآت", "📋 المهام اليومية"]
        ],
        "resize_keyboard": True
    }

    requests.post(API + "sendMessage", json={
        "chat_id": chat_id,
        "text": "🤖 مرحباً بك في بوت الفاتحون\nاختر العملية:",
        "reply_markup": keyboard
    })

@app.route("/")
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json() or {}

    if "message" in data:
        msg = data["message"]
        chat_id = msg["chat"]["id"]
        text = msg.get("text", "")

        if text == "/start":elif text == "🏰 معلومات الحساب":


            send_menu(chat_id)
        elif text == "🏰 معلومات الحساب":
            reply = (
                "🏰 معلومات الحساب\n"
                "🆔 ID: 563037120\n"
                "🌍 السيرفر: 7\n"
                "⚡ القوة: غير متاحة حالياً\n"
                "🏰 مستوى القلعة: غير متاح حالياً"
            )
            requests.post(API + "sendMessage", json={
                "chat_id": chat_id,
                "text": reply
            })
            
    requests.post(API + "sendMessage", json={
        "chat_id": chat_id,
        "text": "🏰 معلومات الحساب\n"
                "🆔 ID: 563037120\n"
                "🌍 السيرفر: 7\n"
                "⚡ القوة: غير متاحة حالياً\n"
                "🏰 مستوى القلعة: غير متاح حالياً"
    })
            send_menu(chat_id)
        else:
            requests.post(API + "sendMessage", json={
                "chat_id": chat_id,
                if text == "/start":
    reply = (
        "🏰 معلومات الحساب\n"
        "🆔 ID: 563037120\n"
        "🌍 السيرفر: 7\n"
        "⚡ القوة: غير متاحة حالياً\n"
        "🏰 مستوى القلعة: غير متاح حالياً"
    )
    requests.post(API + "sendMessage", json={
        "chat_id": chat_id,
        "text": reply
    })
else:
    requests.post(API + "sendMessage", json={
        "chat_id": chat_id,
        "text": "هذا الخيار لم تتم برمجته بعد."
    })  + text +
                "\nهذه وظيفة واجهة التحكم فقط، ولم يُنفذ الأمر داخل اللعبة بعد."
            })

    return "OK"
@app.route("/iphone", methods=["POST"])
def iphone():
    secret = os.environ.get("IPHONE_SECRET", "")
    token = request.headers.get("X-Device-Token", "")

    if not secret or token != secret:
        return {"error": "Unauthorized"}, 401

    data = request.get_json() or {}
    command = data.get("command", "")

    return {
        "status": "received",
        "command": command
    }
    
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
