from dataclasses import dataclass

@dataclass
class Item:
    title: str
    link: str | None = None
    extra: dict | None = None
