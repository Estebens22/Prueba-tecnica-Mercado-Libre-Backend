import json
from pathlib import Path
from typing import List, Optional

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "items.json"


def load_items() -> List[dict]:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


ITEMS_CACHE = load_items()


def get_all_items(limit: int, offset: int):
    return {
        "total": len(ITEMS_CACHE),
        "items": ITEMS_CACHE[offset: offset + limit]
    }


def get_item_by_id(item_id: str):
    for item in ITEMS_CACHE:
        if item.get("id") == item_id:
            return item
    raise ValueError("Item not found")


def search_items(
    query: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    condition: Optional[str] = None
):
    results = ITEMS_CACHE

    if query:
        q = query.lower()
        results = [
            item for item in results
            if q in item.get("title", "").lower()
        ]

    if min_price is not None:
        results = [
            item for item in results
            if item.get("price", 0) >= min_price
        ]

    if max_price is not None:
        results = [
            item for item in results
            if item.get("price", 0) <= max_price
        ]

    if condition:
        results = [
            item for item in results
            if item.get("condition") == condition
        ]

    return {
        "total": len(results),
        "items": results
    }