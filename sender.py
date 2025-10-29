import requests


def send_telegram_message(token, chat_id, message):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }

    requests.post(url, data=payload)


token = "8346017145:AAFt6XAitN_lHBhEYyBIWwoR-O7d4Z56-4w"
chat_id = -4993463719
message = "Ola Mundo!!!"

send_telegram_message(token, chat_id, message)