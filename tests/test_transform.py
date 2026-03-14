import pandas as pd

from utils.transform import transform_data


def test_transform_cleans_and_converts():
    raw_rows = [
        {
            "Title": "Unknown Product",
            "Price": "$100.00",
            "Rating": "Rating: Invalid Rating / 5",
            "Colors": "5 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Men",
        },
        {
            "Title": "T-shirt 2",
            "Price": "$102.15",
            "Rating": "Rating: 3.9 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Women",
        },
        {
            "Title": "T-shirt 2",
            "Price": "$102.15",
            "Rating": "Rating: 3.9 / 5",
            "Colors": "3 Colors",
            "Size": "Size: M",
            "Gender": "Gender: Women",
        },
        {
            "Title": "Pants 16",
            "Price": "Price Unavailable",
            "Rating": "Rating: Not Rated",
            "Colors": "2 Colors",
            "Size": "Size: L",
            "Gender": "Gender: Men",
        },
    ]

    df = transform_data(raw_rows)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 1
    row = df.iloc[0]
    assert row["Title"] == "T-shirt 2"
    assert row["Price"] == 102.15 * 16000
    assert row["Rating"] == 3.9
    assert row["Colors"] == 3
    assert row["Size"] == "M"
    assert row["Gender"] == "Women"