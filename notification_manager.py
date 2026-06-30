from winotify import Notification


def show_notification(upcoming_count, overdue_count):

    message = (
        f"{upcoming_count} equipment(s) due soon\n"
        f"{overdue_count} equipment(s) overdue"
    )

    toast = Notification(
        app_id="Calibration Reminder System",
        title="Calibration Reminder",
        msg=message
    )

    toast.show()