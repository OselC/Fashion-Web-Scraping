import pandas as pd

from utils.load import save_to_csv


def test_save_to_csv(tmp_path):
    df = pd.DataFrame(
        [
            {
                "Title": "T-shirt 2",
                "Price": 1634400.0,
                "Rating": 3.9,
                "Colors": 3,
                "Size": "M",
                "Gender": "Women",
            }
        ]
    )

    output_path = tmp_path / "products.csv"
    saved_path = save_to_csv(df, str(output_path))

    loaded = pd.read_csv(saved_path)
    assert len(loaded) == 1
    assert loaded.loc[0, "Title"] == "T-shirt 2"
    assert float(loaded.loc[0, "Price"]) == 1634400.0