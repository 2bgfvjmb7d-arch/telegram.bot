
import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

training = {}
building = {}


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
    send_message(chat_id, "🪖 اختر نوع الجنود:", keyboard)


def number_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["100", "500", "1000"],
            ["🔙 تدريب الجنود"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "🔢 اختر عدد الجنود:", keyboard)


def building_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["🏰 القلعة", "🏥 المستشفى"],
            ["🪖 الثكنات", "🏭 مصنع المركبات"],
            ["🌾 مباني الموارد", "🔙 القائمة الرئيسية"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "🏗️ اختر المبنى الذي تريد تطويره:", keyboard)


def building_level_menu(chat_id):
    keyboard = {
        "keyboard": [
            ["⬆️ مستوى واحد", "⬆️ مستويان"],
            ["⬆️ ثلاثة مستويات", "🔙 تطوير المباني"]
        ],
        "resize_keyboard": True
    }
    send_message(chat_id, "📈 اختر مقدار التطوير المطلوب:", keyboard)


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
                "keyboard": [["✅ تأكيد الطلب"], ["🔙 تدريب الجنود"]],
                "resize_keyboard": True
            }
            send_message(
                chat_id,
                f"📋 طلب التدريب\nالنوع: {training[chat_id]['type']}\n"
                f"العدد: {text}\n\nهل تؤكد الطلب؟",
                keyboard
            )
        else:
            training_menu(chat_id)

    elif text == "✅ تأكيد الطلب":
        if chat_id in training and "number" in training[chat_id]:
            details = training.pop(chat_id)
            send_message(
                chat_id,
                f"✅ تم تسجيل طلب التدريب\n"
                f"النوع: {details['type']}\n"
                f"العدد: {details['number']}\n"
                "⚠️ لم ينفذ التدريب داخل اللعبة."
            )
        else:
            training_menu(chat_id)

    elif text == "🏗️ تطوير المباني":
        building[chat_id] = {}
        building_menu(chat_id)

    elif text in [
        "🏰 القلعة", "🏥 المستشفى", "🪖 الثكنات",
        "🏭 مصنع المركبات", "🌾 مباني الموارد"
    ]:
        building[chat_id] = {"name": text}
        building_level_menu(chat_id)

    elif text in [
        "⬆️ مستوى واحد", "⬆️ مستويان", "⬆️ ثلاثة مستويات"
    ]:
        if chat_id in building and "name" in building[chat_id]:
            building[chat_id]["level"] = text
            keyboard = {
                "keyboard": [
                    ["✅ تأكيد التطوير"],
                    ["🔙 تطوير المباني"]
                ],
                "resize_keyboard": True
            }
            send_message(
                chat_id,
                f"📋 طلب تطوير المبنى\n"
                f"المبنى: {building[chat_id]['name']}\n"
                f"التطوير: {text}\n\n"
                "هل تريد تأكيد الطلب؟",
                keyboard
            )
        else:
            building_menu(chat_id)

    elif text == "✅ تأكيد التطوير":
        if chat_id in building and "level" in building[chat_id]:
            details = building.pop(chat_id)
            send_message(
                chat_id,
                f"✅ تم تسجيل طلب التطوير\n"
                f"المبنى: {details['name']}\n"
                f"المقدار: {details['level']}\n"
                "⚠️ لم ينفذ التطوير داخل اللعبة."
            )
        else:
            building_menu(chat_id)

    elif text == "🔙 تطوير المباني":
        building_menu(chat_id)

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
