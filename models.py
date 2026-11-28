from dataclasses import dataclass, fields
from enum import Enum


class MediaType(Enum): #Перечисление типов медиа-элементов
    BOOK = "книга"
    FILM = "фильм"
    GAME = "игра"
    MUSIC = "музыка"


class Status(Enum): #Перечисление статусов медиа-элементов
    WANT = "хочу изучить"
    IN_PROGRESS = "в процессе"
    DONE = "изучено"
    DROPPED = "брошено"


@dataclass
class MediaItem: #Класс базового медиа-элемента
    id: int
    media_type: MediaType
    title: str
    year: int
    author: str
    status: Status = Status.WANT
    rating: int | None = None

    def describe(self) -> str: #Вывод информации о медиа-элементе
        return f"{self.title} ({self.year}) — {self.author}"

    def to_dict(self) -> dict: #Преобразование в словарь
        d = dict(self.__dict__)
        d["media_type"] = self.media_type.value
        d["status"] = self.status.value
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "MediaItem": #Создание экземпляра из словаря
        data = dict(d)
        data["media_type"] = MediaType(data["media_type"])
        if "status" in data:
            data["status"] = Status(data["status"])
        target_cls = _CLASS_BY_TYPE.get(data["media_type"], cls)
        allowed = {f.name for f in fields(target_cls)}
        data = {k: v for k, v in data.items() if k in allowed}
        return target_cls(**data)




@dataclass
class Book(MediaItem): #Дополнительный класс для книг, наследуется от MediaItem
    pages: int = 0


@dataclass
class Film(MediaItem): #Дополнительный класс для фильмов, наследуется от MediaItem
    director: str = ""


@dataclass
class Game(MediaItem): #Дополнительный класс для игр, наследуется от MediaItem
    platform: str = ""


_CLASS_BY_TYPE = {
    MediaType.BOOK: Book,
    MediaType.FILM: Film,
    MediaType.GAME: Game,
}
