"""Squelette simple pour l'envoi de messages via un bot Telegram."""
import os

def load_config():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Configure TELEGRAM_BOT_TOKEN et TELEGRAM_CHAT_ID dans un fichier .env")
        return None
    return {"token": token, "chat_id": chat_id}

if __name__ == "__main__":
    cfg = load_config()
    if cfg:
        print("Configuration Telegram prête.")
