import sqlite3

conn = sqlite3.connect("calibration.db")

cursor = conn.cursor()

cursor.execute("""
DELETE FROM reminder_status
""")

conn.commit()

conn.close()

print("Snooze cleared.")