import time
from datetime import datetime

from main import run_reminder_check

from database import (
    get_last_notification_date,
    save_last_notification_date
)

print("Calibration Reminder Service Started")

while True:

    now = datetime.now()

    today = now.strftime("%Y-%m-%d")

    last_date = get_last_notification_date()

    if (
        now.hour == 10
        and now.minute == 0
        and last_date != today
    ):

        print("Running reminder check...")

        run_reminder_check()

        save_last_notification_date(today)

        print(f"Reminder shown for {today}")

        time.sleep(60)

    time.sleep(20)