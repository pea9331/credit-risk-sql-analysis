from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "interim"
    / "credit_card_clients.csv"
)

FIGURES_DIR = PROJECT_ROOT / "figures"


def load_credit_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"CSV文件不存在：{DATA_PATH}")

    return pd.read_csv(DATA_PATH)