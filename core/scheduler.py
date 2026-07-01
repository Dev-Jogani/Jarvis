import schedule

from tasks.good_morning import run_good_morning
from config import GOOD_MORNING_TIME


def setup_schedule():
    schedule.every().day.at(GOOD_MORNING_TIME).do(run_good_morning)


def run_pending():
    schedule.run_pending()
