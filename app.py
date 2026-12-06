import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "")
PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN", "")
OWNER_PSID = os.environ.get("OWNER_PSID", "")
GRAPH_API_VERSION = os.environ.get("GRAPH_API_VERSION", "v23.0")

HELP_TEXT = (
    "👑 ORIGINAL KING\n\n"
    "الأوامر المتاحة:\n"
    "/help - عرض المساعدة\n"
    "/status - حالة البوت\n"
    "/players - حالة نظام اللاعبين\n"
    "/cards - حالة نظام البطاقات\n"
    "/battle - حالة نظام المعارك\n"
    "/warnings - حالة نظام الإنذارات\n"
)

def send_message(recipient_id, text):
    """Send a text reply through the official Messenger Send API."""
    if not PAGE_ACCESS_TOKEN:
        app.logger.error("PAGE_ACCESS_TOKEN is missing.")
        return

    url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/me/messages"
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text},
        "messaging_type": "RESPONSE",
    }
    response = requests.post(
        url,
        params={"access_token": PAGE_ACCESS_TOKEN},
        json=payload,
        timeout=15,
    )
    if not response.ok:
        app.logger.error("Messenger API error: %s", response.text)

def handle_command(sender_id, message_text):
    command = (message_text or "").strip().lower()

    if command in ("/help", "help", "مساعدة"):
        return HELP_TEXT

    if command in ("/status", "status", "حالة"):
        return "🟢 ORIGINAL KING يعمل. هذه النسخة التأسيسية."

    owner_commands = {
        "/players": "👥 نظام اللاعبين: سيتم تفعيله في المرحلة التالية.",
        "/cards": "🃏 نظام البطاقات: سيتم تفعيله في المرحلة التالية.",
        "/battle": "⚔️ نظام المعارك: سيتم تفعيله في المرحلة التالية.",
        "/warnings": "⚠️ نظام الإنذارات: سيتم تفعيله في المرحلة التالية.",
    }

    if command in owner_commands:
        if not OWNER_PSID or sender_id != OWNER_PSID:
            return "⛔ هذا الأمر مخصص لمالك النظام."
        return owner_commands[command]

    if command.startswith("/"):
        return "لم أفهم هذا الأمر. أرسل /help لعرض الأوامر."

    return None

@app.get("/")
def home():
    return jsonify({
        "system": "ORIGINAL KING",
        "status": "online",
        "version": "1.0"
    })

@app.get("/webhook")
def verify_webhook():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and VERIFY_TOKEN and token == VERIFY_TOKEN:
        return challenge or "", 200
    return "Verification failed", 403

@app.post("/webhook")
def receive_webhook():
    data = request.get_json(silent=True) or {}

    if data.get("object") != "page":
        return "Not a page event", 404

    for entry in data.get("entry", []):
        for event in entry.get("messaging", []):
            sender_id = (event.get("sender") or {}).get("id")
            message = event.get("message") or {}

            # Ignore message echoes and non-text events in this starter version.
            if not sender_id or message.get("is_echo"):
                continue

            text = message.get("text")
            if not text:
                continue

            reply = handle_command(sender_id, text)
            if reply:
                send_message(sender_id, reply)

    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
