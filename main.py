
import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)


def send_message(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(API + "sendMessage", json=data, timeout=20)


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
    send_message(chat_id, "🤖 مرحباً بك في بوت الفاتحون\nاختر العملية:", keyboard)


def army_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["📊 معلومات الجيش", "🪖 تدريب الجيش"],
            ["⬆️ تطوير الجنود", "🚩 إرسال القوات"],
            ["🦸 الأبطال", "🔙 القائمة الرئيسية"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "⚔️ إدارة الجيش\nاختر العملية:", keyboard)


@app.route("/")
def home():
    return "Bot is running!"


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json() or {}

    if "message" not in data:
        return "OK"

    msg = data["message"]
    chat_id = msg["chat"]["id"]
    text = msg.get("text", "")

    if text == "/start":
        send_menu(chat_id)

    elif text == "⚔️ الجيش":
        army_menu(chat_id)

    elif text == "📊 معلومات الجيش":
        send_message(chat_id, "📊 معلومات الجيش\n\nبيانات القوة والجنود تحتاج إلى ربط اللعبة.")

    elif text == "🪖 تدريب الجيش":
        send_message(chat_id, "🪖 تدريب الجنود\n\nالتدريب الفعلي يحتاج إلى ربط مصرح به مع اللعبة.")

    elif text == "⬆️ تطوير الجنود":
        send_message(chat_id, "⬆️ تطوير الجنود\n\nهذه الوظيفة بانتظار الربط مع اللعبة.")

    elif text == "🚩 إرسال القوات":
        send_message(chat_id, "🚩 إرسال القوات\n\nهذه الوظيفة بانتظار الربط مع اللعبة.")

    elif text == "🦸 الأبطال":
        send_message(chat_id, "🦸 إدارة الأبطال\n\nبيانات الأبطال تحتاج إلى ربط اللعبة.")

    elif text == "🔙 القائمة الرئيسية":
        send_menu(chat_id)

    elif text == "🏰 معلومات الحساب":
        send_message(chat_id, "🏰 معلومات الحساب\n🆔 ID: 563037120\n🌍 السيرفر: 7")

    else:
        send_message(chat_id, "هذه الوظيفة لم تتم برمجتها بعد.")

    return "OK"


@app.route("/iphone", methods=["POST"])
def iphone():
    secret = os.environ.get("IPHONE_SECRET", "")
    token = request.headers.get("X-Device-Token", "")

    if not secret or token != secret:
        return {"error": "Unauthorized"}, 401

    data = request.get_json() or {}
    return {"status": "received", "command": data.get("command", "")}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
