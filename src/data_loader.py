from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_roles() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "roles.csv")


def load_resources() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "resources.csv")
