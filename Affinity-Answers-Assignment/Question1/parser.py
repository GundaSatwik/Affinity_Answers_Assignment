from bs4 import BeautifulSoup
from models import Product


def parse_products(html: str) -> list[Product]:
    soup = BeautifulSoup(html, "lxml")

    products = []

    cards = soup.select("div.product-grid-item")

    for card in cards:

        title = card.select_one("h3.product-entities-title a")

        if not title:
            continue

        name = title.get_text(strip=True)
        url = title.get("href")

        price = card.select_one("span.price .ins .amount")

        products.append(
            Product(
                name=name,
                price=price.get_text(strip=True) if price else None,
                availability=None,
                brand=None,
                product_url=url,
            )
        )

    return products