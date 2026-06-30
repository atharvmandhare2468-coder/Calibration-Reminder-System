import os
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXCEL_FOLDER = os.path.join(
    BASE_DIR,
    "data"
)

DATABASE_NAME = os.path.join(
    BASE_DIR,
    "calibration.db"
)

REMINDER_DAYS = 15