import logging
from urllib.parse import quote

import requests

BASE_URL = "https://mdcomputers.in"

HEADERS = {
    "User-Agent":
        (
            "Mozilla/5.0 "
            "(Windows NT 10.0; Win64; x64)"
        )
}


def build_search_url(search_term: str) -> str:
    """Construct the search URL."""

    encoded = quote(search_term.strip())

    return (
        f"{BASE_URL}"
        f"/?route=product/search&search={encoded}"
    )


def fetch_page(search_term: str) -> str:
    """
    Fetch search results HTML.

    Raises:
        ValueError
        requests.RequestException
    """

    if not search_term.strip():
        raise ValueError("Search term cannot be empty.")

    url = build_search_url(search_term)

    session = requests.Session()

    response = session.get(
        url,
        headers=HEADERS,
        timeout=15,
    )

    response.raise_for_status()

    logging.info("Fetched %s", url)

    return response.text