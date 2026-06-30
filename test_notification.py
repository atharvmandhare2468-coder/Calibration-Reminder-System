from winotify import Notification
import time

toast = Notification(
    app_id="Calibration Reminder System",
    title="Test Notification",
    msg="If you can see this, winotify is working."
)

toast.show()

print("Notification Sent")

time.sleep(15)