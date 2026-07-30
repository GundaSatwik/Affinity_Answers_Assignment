import argparse
import logging

from exporter import export_csv, export_json
from parser import parse_products
from utils import fetch_page


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)


def main() -> None:

    parser = argparse.ArgumentParser(
        description="MDComputers Product Scraper"
    )

    parser.add_argument(
        "search",
        help="Search term",
    )

    parser.add_argument(
        "--csv",
        action="store_true",
        help="Export CSV",
    )

    args = parser.parse_args()

    html = fetch_page(args.search)

    products = parse_products(html)

    export_json(products)

    if args.csv:
        export_csv(products)

    print(f"{len(products)} products exported.")


if __name__ == "__main__":
    main()