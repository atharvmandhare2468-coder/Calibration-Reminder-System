import sqlite3

from config import DATABASE_NAME
from datetime import datetime, timedelta

def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Calibration Records Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS calibration_records(

        equipment_id TEXT PRIMARY KEY,

        sr_no INTEGER,
        lab_name TEXT,
        equipment_name TEXT,
        model_name TEXT,
        equipment_no TEXT,
        qty INTEGER,
        equipment_range TEXT,
        accuracy TEXT,

        certificate_no TEXT,

        calibration_date TEXT,
        due_date TEXT,

        calibration_by TEXT
    )
    """)

    # Reminder Status Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reminder_status(

        id INTEGER PRIMARY KEY,

        snoozed_until TEXT,

        last_notification_date TEXT
    )
    """)

    conn.commit()
    conn.close()


def sync_excel_to_db(df):

    conn = get_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
        INSERT OR REPLACE INTO calibration_records(

            equipment_id,
            sr_no,
            lab_name,
            equipment_name,
            model_name,
            equipment_no,
            qty,
            equipment_range,
            accuracy,
            certificate_no,
            calibration_date,
            due_date,
            calibration_by

        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            str(row["Equipment ID No"]),
            row["Sr No"],
            row["Lab Name"],
            row["Equipment Name"],
            row["Model Name"],
            row["Equipment No"],
            row["Qty"],
            row["Range"],
            row["Accuracy/Least Count"],
            row["Calibration Certificate No"],
            str(row["Calibration Date"]),
            str(row["Calibration Due Date"]),
            row["Calibration By"]
        ))

    conn.commit()
    conn.close()

    print("Excel data synced successfully.")

def save_snooze():

    conn = get_connection()
    cursor = conn.cursor()

    snoozed_until = (
        datetime.now() + timedelta(days=1)
    ).replace(
        hour=10,
        minute=0,
        second=0,
        microsecond=0
    )

    cursor.execute("""
    UPDATE reminder_status
    SET snoozed_until = ?
    WHERE id = 1
    """, (str(snoozed_until),))

    if cursor.rowcount == 0:

        cursor.execute("""
        INSERT INTO reminder_status(
            id,
            snoozed_until,
            last_notification_date
        )
        VALUES (?, ?, NULL)
        """, (1, str(snoozed_until)))

    conn.commit()
    conn.close()

def is_snoozed():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT snoozed_until
    FROM reminder_status
    WHERE id = 1
    """)

    row = cursor.fetchone()

    conn.close()

    if not row:
        return False

    if not row[0]:
        return False

    snoozed_until = datetime.fromisoformat(row[0])

    return datetime.now() < snoozed_until


def get_last_notification_date():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT last_notification_date FROM reminder_status WHERE id = 1"
    )

    row = cursor.fetchone()

    conn.close()

    return row[0] if row else None


def save_last_notification_date(date_str):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE reminder_status
    SET last_notification_date = ?
    WHERE id = 1
    """, (date_str,))

    if cursor.rowcount == 0:

        cursor.execute("""
        INSERT INTO reminder_status(
            id,
            snoozed_until,
            last_notification_date
        )
        VALUES (1, NULL, ?)
        """, (date_str,))

    conn.commit()
    conn.close()