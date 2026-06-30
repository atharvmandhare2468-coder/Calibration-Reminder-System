from datetime import datetime
import pandas as pd

from database import get_connection
from config import REMINDER_DAYS


def get_due_equipment():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM calibration_records
    """)

    records = cursor.fetchall()

    conn.close()

    upcoming = []
    overdue = []

    today = datetime.today().date()

    for record in records:

        equipment_id = record[0]
        lab_name = record[2]
        equipment_name = record[3]
        due_date = record[11]


        due_date = pd.to_datetime(due_date).date()

        days_left = (due_date - today).days

        equipment = {
            "equipment_id": record[0],
            "sr_no": record[1],
            "lab_name": record[2],
            "equipment_name": record[3],
            "model_name": record[4],
            "equipment_no": record[5],
            "qty": record[6],
            "range": record[7],
            "accuracy": record[8],
            "certificate_no": record[9],
            "calibration_date": record[10],
            "due_date": due_date,
            "calibration_by": record[12],
            "days_left": days_left
        }

        if days_left < 0:
            overdue.append(equipment)

        elif days_left <= REMINDER_DAYS:
            upcoming.append(equipment)

    return upcoming, overdue