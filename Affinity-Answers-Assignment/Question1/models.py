from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    """Represents a product extracted from the search results."""

    name: str
    price: Optional[str]
    availability: Optional[str]
    brand: Optional[str]
    product_url: str
