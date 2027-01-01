from pathlib import Path

import pandas as pd


def load_data():
    data_path = (
        Path.home()
        / "Downloads"
        / "Market_Wise_Price_Arrival_23-12-2026_11-23-21_PM_cleaned.csv"
    )
    return pd.read_csv(data_path)
