import csv
import json
from dataclasses import asdict
from pathlib import Path

from models import Product


OUTPUT = Path("output")

OUTPUT.mkdir(exist_ok=True)


def export_json(products: list[Product]) -> None:

    file = OUTPUT / "products.json"

    with open(file, "w", encoding="utf-8") as f:
        json.dump(
            [asdict(p) for p in products],
            f,
            indent=4,
        )


def export_csv(products: list[Product]) -> None:

    file = OUTPUT / "products.csv"

    with open(file, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "name",
                "price",
                "availability",
                "brand",
                "product_url",
            ],
        )

        writer.writeheader()

        for product in products:
            writer.writerow(asdict(product))
