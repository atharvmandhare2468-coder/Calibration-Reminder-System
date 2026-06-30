from excel_reader import read_calibration_data

from database import (
    create_tables,
    sync_excel_to_db,
    is_snoozed
)

from reminder_engine import get_due_equipment
from summary_window import SummaryWindow
from notification_manager import show_notification


def run_reminder_check():

    create_tables()

    df = read_calibration_data()

    sync_excel_to_db(df)

    upcoming, overdue = get_due_equipment()

    if not upcoming and not overdue:
        return

    if is_snoozed():
        return

    show_notification(
        len(upcoming),
        len(overdue)
    )

    SummaryWindow(
        upcoming,
        overdue
    )


if __name__ == "__main__":

    run_reminder_check()