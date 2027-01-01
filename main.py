
import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

training = {}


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
    send_message(chat_id, "🤖 القائمة الرئيسية:", keyboard)


def army_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["📊 معلومات الجيش", "🪖 تدريب الجيش"],
            ["⬆️ تطوير الجنود", "🚩 إرسال القوات"],
            ["🦸 الأبطال", "🔙 القائمة الرئيسية"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "⚔️ إدارة الجيش:", keyboard)


def training_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["🛡️ المشاة", "🚙 المركبات"],
            ["🔙 القائمة الرئيسية"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "🪖 اختر نوع الجنود للتدريب:", keyboard)


def number_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["100", "500", "1000"],
            ["🔙 تدريب الجنود"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "🔢 اختر عدد الجنود:", keyboard)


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

    elif text in ["🪖 تدريب الجنود", "🪖 تدريب الجيش"]:
        training[chat_id] = {}
        training_menu(chat_id)

    elif text in ["🛡️ المشاة", "🚙 المركبات"]:
        training.setdefault(chat_id, {})
        training[chat_id]["type"] = text
        number_menu(chat_id)

    elif text in ["100", "500", "1000"]:
        if chat_id in training and "type" in training[chat_id]:
            training[chat_id]["number"] = int(text)
            keyboard = {
                "keyboard": [
                    ["✅ تأكيد الطلب"],
                    ["🔙 تدريب الجنود"]
                ],
                "resize_keyboard": True
            }
            send_message(
                chat_id,
                "📋 مراجعة طلب التدريب\n"
                f"نوع الجنود: {training[chat_id]['type']}\n"
                f"العدد: {text}\n\n"
                "هل تريد تأكيد الطلب؟",
                keyboard
            )
        else:
            training_menu(chat_id)

    elif text == "✅ تأكيد الطلب":
        if chat_id in training and "number" in training[chat_id]:
            details = training.pop(chat_id)
            send_message(
                chat_id,
                "✅ تم تسجيل طلب التدريب في البوت.\n"
                f"النوع: {details['type']}\n"
                f"العدد: {details['number']}\n\n"
                "⚠️ لم يتم تنفيذ التدريب داخل اللعبة؛ "
                "يلزم ربط تقني مصرح به مع اللعبة."
            )
        else:
            training_menu(chat_id)

    elif text == "🔙 تدريب الجنود":
        training_menu(chat_id)

    elif text == "⚔️ الجيش":
        army_menu(chat_id)

    elif text == "📊 معلومات الجيش":
        send_message(chat_id, "📊 معلومات الجيش\nبيانات الجيش تحتاج إلى ربط اللعبة.")

    elif text == "⬆️ تطوير الجنود":
        send_message(chat_id, "⬆️ تطوير الجنود\nهذه الوظيفة بانتظار الربط.")

    elif text == "🚩 إرسال القوات":
        send_message(chat_id, "🚩 إرسال القوات\nهذه الوظيفة بانتظار الربط.")

    elif text == "🦸 الأبطال":
        send_message(chat_id, "🦸 إدارة الأبطال\nهذه الوظيفة بانتظار الربط.")

    elif text == "🏰 معلومات الحساب":
        send_message(chat_id, "🏰 معلومات الحساب\n🌍 السيرفر: 7")

    elif text == "🔙 القائمة الرئيسية":
        send_menu(chat_id)

    else:
        send_message(chat_id, "اختر عملية من القائمة.")

    return "OK"


@app.route("/iphone", methods=["POST"])
def iphone():
    secret = os.environ.get("IPHONE_SECRET", "")
    token = request.headers.get("X-Device-Token", "")

    if not secret or token != secret:
        return {"error": "Unauthorized"}, 401

    data = request.get_json() or {}
    return {
        "status": "received",
        "command": data.get("command", "")
    }


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
