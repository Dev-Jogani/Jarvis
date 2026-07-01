import os
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")


OFFSET = 0


def get_updates():
    global OFFSET

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"

    response = requests.get(
        url,
        params={
            "offset": OFFSET
        },
        timeout=10
    )

    data = response.json()

    messages = []

    for update in data.get("result", []):

        OFFSET = update["update_id"] + 1

        if "message" in update:

            message = update["message"]

            messages.append({
                "name": message["from"].get("first_name"),
                "chat_id": message["chat"]["id"],
                "text": message.get("text", "")
            })

    return messages


def verify_token():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"

    try:
        response = requests.get(url, timeout=5)
    except requests.RequestException:
        return False

    return response.status_code == 200


def send_message(chat_id: str, message: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message,
    }

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("✅ Message sent successfully!")
    else:
        print("❌ Failed")
        print(response.text)
