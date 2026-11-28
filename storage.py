import json
import os

from models import MediaItem
from logic import Catalog

DATA_FILE = "data.json"


def save(catalog: Catalog) -> None: #Сохранение каталога в файл
    data = {"items": [item.to_dict() for item in catalog.items]}
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load() -> Catalog: #Загрузка каталога из файла
    catalog = Catalog()
    if not os.path.exists(DATA_FILE):
        return catalog
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, KeyError):
        return catalog
    catalog.items = [MediaItem.from_dict(d) for d in data.get("items", [])]
    if catalog.items:
        catalog._next_id = max(i.id for i in catalog.items) + 1
    return catalog
