import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

GOOD_MORNING_TIME = os.getenv("GOOD_MORNING_TIME", "08:00")
