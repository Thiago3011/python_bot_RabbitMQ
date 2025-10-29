import requests

def send_telegram_message(message: str) -> None:
    token = "8346017145:AAFt6XAitN_lHBhEYyBIWwoR-O7d4Z56-4w"
    chat_id = -4993463719

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }

    requests.post(url, data=payload)


