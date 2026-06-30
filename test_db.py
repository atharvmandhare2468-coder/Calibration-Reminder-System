import sqlite3

conn = sqlite3.connect("calibration.db")

cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM calibration_records"
)

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()