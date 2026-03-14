from __future__ import annotations

import re
from typing import Iterable

import pandas as pd

USD_TO_IDR = 16000
INVALID_TITLES = {"Unknown Product", "", None}
INVALID_RATINGS = {"Invalid Rating", "Not Rated", None}
INVALID_PRICES = {"Price Unavailable", None}


def _clean_text(value: str | None) -> str | None:
    if value is None:
        return None
    text = " ".join(str(value).split())
    return text.strip()


def _extract_numeric(value: str | None) -> float | None:
    if value is None:
        return None
    match = re.search(r"([0-9]+(?:\.[0-9]+)?)", str(value))
    return float(match.group(1)) if match else None


def _parse_price(value: str | None) -> float | None:
    if value is None:
        return None
    text = _clean_text(value)
    if text in INVALID_PRICES:
        return None
    number = _extract_numeric(text)
    return number


def _parse_rating(value: str | None) -> float | None:
    if value is None:
        return None
    text = _clean_text(value)
    if text is None:
        return None
    lowered = text.lower()
    for invalid in INVALID_RATINGS:
        if invalid and invalid.lower() in lowered:
            return None
    number = _extract_numeric(text)
    return number


def _parse_colors(value: str | None) -> int | None:
    number = _extract_numeric(value)
    return int(number) if number is not None else None


def _parse_size(value: str | None) -> str | None:
    text = _clean_text(value)
    if text is None:
        return None
    return text.replace("Size:", "").strip()


def _parse_gender(value: str | None) -> str | None:
    text = _clean_text(value)
    if text is None:
        return None
    return text.replace("Gender:", "").strip()


def _is_invalid_title(value: str | None) -> bool:
    if value is None:
        return True
    cleaned = _clean_text(value)
    return cleaned in INVALID_TITLES


def transform_data(rows: Iterable[dict]) -> pd.DataFrame:
    try:
        df = pd.DataFrame(list(rows))
        if df.empty:
            return df

        df["Title"] = df["Title"].apply(_clean_text)
        df["Price"] = df["Price"].apply(_parse_price)
        df["Rating"] = df["Rating"].apply(_parse_rating)
        df["Colors"] = df["Colors"].apply(_parse_colors)
        df["Size"] = df["Size"].apply(_parse_size)
        df["Gender"] = df["Gender"].apply(_parse_gender)

        if "timestamp" in df.columns:
            df["timestamp"] = df["timestamp"].apply(_clean_text)

        df = df[~df["Title"].apply(_is_invalid_title)]
        df = df.dropna(subset=["Title", "Price", "Rating", "Colors", "Size", "Gender"])

        df["Price"] = df["Price"] * USD_TO_IDR

        df = df.drop_duplicates()

        df["Price"] = df["Price"].astype("float64")
        df["Rating"] = df["Rating"].astype("float64")
        df["Colors"] = df["Colors"].astype("int64")
        df["Size"] = df["Size"].astype(str)
        df["Gender"] = df["Gender"].astype(str)

        columns = ["Title", "Price", "Rating", "Colors", "Size", "Gender"]
        if "timestamp" in df.columns:
            columns.append("timestamp")
        df = df[columns]
        return df.reset_index(drop=True)
    except Exception as exc:
        print(f"[transform] transform_data failed: {exc}")
        return pd.DataFrame()


__all__ = ["transform_data"]