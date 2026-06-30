import os
import pandas as pd

from config import EXCEL_FOLDER


def get_calibration_file():
    """
    Finds the first Excel file containing
    the word 'Calibration' in its filename.
    """

    for file in os.listdir(EXCEL_FOLDER):

        if (
            file.endswith(".xlsx")
            and "calibration" in file.lower()
        ):
            return os.path.join(EXCEL_FOLDER, file)

    return None


def read_calibration_data():

    file_path = get_calibration_file()

    if not file_path:
        raise FileNotFoundError(
            "No Excel file containing 'Calibration' found."
        )

    df = pd.read_excel(file_path)

    return df