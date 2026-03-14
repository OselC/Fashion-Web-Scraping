from __future__ import annotations

import os
from typing import Optional

import pandas as pd


def save_to_csv(df: pd.DataFrame, filepath: str = "products.csv") -> str:
    try:
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        df.to_csv(filepath, index=False)
        return filepath
    except Exception as exc:
        print(f"[load] save_to_csv failed: {exc}")
        raise


__all__ = ["save_to_csv"]