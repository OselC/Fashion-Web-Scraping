from utils.extract import parse_page


SAMPLE_HTML = """
<html>
  <body>
    <div class="product-details">
      <h3 class="product-title">T-shirt 2</h3>
      <span class="price">$102.15</span>
      <p>Rating: 3.9 / 5</p>
      <p>Gender: Women</p>
      <p>3 Colors</p>
      <p>Size: M</p>
    </div>
  </body>
</html>
"""


def test_parse_page_single_product():
    rows = parse_page(SAMPLE_HTML, timestamp="2025-02-10 13:54:32")
    assert len(rows) == 1
    row = rows[0]
    assert row["Title"] == "T-shirt 2"
    assert row["Price"] == "$102.15"
    assert row["Rating"] == "Rating: 3.9 / 5"
    assert row["Colors"] == "3 Colors"
    assert row["Size"] == "Size: M"
    assert row["Gender"] == "Gender: Women"
    assert row["timestamp"] == "2025-02-10 13:54:32"