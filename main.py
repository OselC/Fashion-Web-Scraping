from __future__ import annotations

import argparse

from utils.extract import scrape_all_pages
from utils.load import save_to_csv
from utils.transform import transform_data


def run_pipeline(start_page: int, end_page: int, output: str) -> None:
    raw_rows = scrape_all_pages(start_page=start_page, end_page=end_page)
    cleaned = transform_data(raw_rows)
    save_to_csv(cleaned, output)
    print(f"Saved {len(cleaned)} records to {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="ETL pipeline for Fashion Studio")
    parser.add_argument("--start-page", type=int, default=1)
    parser.add_argument("--end-page", type=int, default=50)
    parser.add_argument("--output", type=str, default="products.csv")
    args = parser.parse_args()

    run_pipeline(args.start_page, args.end_page, args.output)


if __name__ == "__main__":
    main()