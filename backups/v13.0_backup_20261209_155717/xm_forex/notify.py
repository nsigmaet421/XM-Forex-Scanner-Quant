# Telegram opcional. Nunca rompe el escaner.
import os
import requests


def send(text):
    tok = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat = os.getenv("TELEGRAM_CHAT_ID", "")
    if not tok or not chat:
        return False
    try:
        requests.post(
            "https://api.telegram.org/bot" + tok + "/sendMessage",
            json={"chat_id": chat, "text": text},
            timeout=10
        )
        return True
    except Exception:
        return False
