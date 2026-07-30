import requests

def fetch(url, headers=None, timeout=10):
    """Fetch page content and return text. Raises on non-200 status."""
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp.text

if __name__ == "__main__":
    print('This is a scraper stub. Import and use `fetch(url)` from other modules.')
