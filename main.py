import sys
import time

from core.receiver import run_listener
from core.scheduler import setup_schedule, run_pending
from providers.telegram import get_updates, send_message, verify_token
from config import BOT_TOKEN


def start_listener():

    print("Telegram listener started")

    while True:

        try:
            run_listener(get_updates, send_message)
            run_pending()

        except Exception as e:
            print("Receiver error:", e)

        time.sleep(2)


if __name__ == "__main__":

    if not BOT_TOKEN or not verify_token():
        print("BOT_TOKEN is invalid, missing, or unreachable. Check your .env file and internet connection.")
        sys.exit(1)

    setup_schedule()

    start_listener()
