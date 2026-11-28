from models import MediaItem, MediaType, Status, Book, Film, Game, _CLASS_BY_TYPE


class Catalog:
    def __init__(self) -> None:
        self.items: list[MediaItem] = []
        self._next_id: int = 1

    def add_item(self, media_type: MediaType, title: str, year: int,
                 author: str, **kwargs) -> MediaItem:
        cls = _CLASS_BY_TYPE.get(media_type, MediaItem)
        item = cls(id=self._next_id, media_type=media_type,
                   title=title, year=year, author=author, **kwargs)
        self._next_id += 1
        self.items.append(item)
        return item

    def get(self, item_id: int) -> MediaItem | None:
        return next((i for i in self.items if i.id == item_id), None)

    def find(self, query: str) -> list[MediaItem]:
        q = query.strip().lower()
        return [i for i in self.items if q in i.title.lower()]

    def by_type(self, media_type: MediaType) -> list[MediaItem]:
        return [i for i in self.items if i.media_type == media_type]

    def by_status(self, status: Status) -> list[MediaItem]:
        return [i for i in self.items if i.status == status]

    def set_progress(self, item_id: int, status: Status,
                     rating: int | None) -> None:
        item = self.get(item_id)
        if item is not None:
            item.status = status
            item.rating = rating
