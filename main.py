from storage import load, save
from logic import Catalog
from models import MediaType, Status


def input_int(prompt: str, default: int | None = None,
              allow_empty: bool = False) -> int | None:
    while True:
        raw = input(prompt).strip()
        if raw == "":
            if allow_empty:
                return default
            if default is not None:
                return default
        elif raw.lstrip("-").isdigit():
            return int(raw)
        print("Нужны только цифры, попробуйте ещё раз.")


def input_media_type() -> MediaType:
    options = [
        (MediaType.BOOK, "книга"),
        (MediaType.FILM, "фильм"),
        (MediaType.GAME, "игра"),
        (MediaType.MUSIC, "музыка"),
    ]
    print("Выберите тип:")
    for num, (_, label) in enumerate(options, start=1):
        print(f"  {num} — {label}")
    while True:
        raw = input("> ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1][0]
        print("Введите цифру от 1 до 4.")


def input_status() -> Status:
    options = [
        (Status.WANT, "хочу изучить"),
        (Status.IN_PROGRESS, "в процессе"),
        (Status.DONE, "изучено"),
        (Status.DROPPED, "брошено"),
    ]
    print("Выберите статус:")
    for num, (_, label) in enumerate(options, start=1):
        print(f"  {num} — {label}")
    while True:
        raw = input("> ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1][0]
        print("Введите цифру от 1 до 4.")


def print_item(item) -> None:
    rating = item.rating if item.rating is not None else "—"
    print(f"[{item.id}] {item.describe()} | {item.media_type.value} | "
          f"{item.status.value} | оценка: {rating}")


def select_item(catalog: Catalog):
    if not catalog.items:
        print("Список пуст — сначала что-нибудь добавьте.")
        return None
    for num, item in enumerate(catalog.items, start=1):
        print(f"  {num} — [{item.id}] {item.describe()} ({item.media_type.value})")
    while True:
        raw = input("Номер записи (Enter — отмена): ").strip()
        if raw == "":
            return None
        if raw.isdigit() and 1 <= int(raw) <= len(catalog.items):
            return catalog.items[int(raw) - 1]
        print("Введите цифру из списка.")


def change_status(catalog: Catalog, item) -> None:
    status = input_status()
    rating = input_int("Оценка (0–10, Enter — нет): ", allow_empty=True)
    if rating is not None and not 0 <= rating <= 10:
        print("Оценка должна быть от 0 до 10 — оставлю без оценки.")
        rating = None
    catalog.set_progress(item.id, status, rating)
    print("Готово.")


def main():
    catalog = load()
    while True:
        print("\n=== My Lovable Memes ===")
        print("1 — добавить объект, 2 — список, 3 — найти, "
              "4 — сменить статус, 5 — фильтр по статусу, 0 — выход")
        choice = input("> ").strip()

        match choice:
            case "1":
                media_type = input_media_type()
                title = input("Название: ")
                year = input_int("Год: ")
                author = input("Автор/режиссёр: ")
                kwargs = {}
                match media_type:
                    case MediaType.BOOK:
                        kwargs["pages"] = input_int("Страниц: ", default=0)
                    case MediaType.FILM:
                        kwargs["director"] = input("Режиссёр: ")
                    case MediaType.GAME:
                        kwargs["platform"] = input("Платформа: ")
                item = catalog.add_item(media_type, title, year, author, **kwargs)
                print(f"Добавлено: [{item.id}] {item.title}")

            case "2":
                if not catalog.items:
                    print("Список пуст.")
                for item in catalog.items:
                    print_item(item)

            case "3":
                query = input("Что ищем: ")
                found = catalog.find(query)
                if not found:
                    print("Ничего не нашлось.")
                    continue
                for num, item in enumerate(found, start=1):
                    print(f"  {num} — [{item.id}] {item.describe()} "
                          f"({item.media_type.value})")
                raw = input("Номер для смены статуса (Enter — отмена): ").strip()
                if raw.isdigit() and 1 <= int(raw) <= len(found):
                    change_status(catalog, found[int(raw) - 1])

            case "4":
                item = select_item(catalog)
                if item is not None:
                    change_status(catalog, item)

            case "5":
                status = input_status()
                rows = catalog.by_status(status)
                if not rows:
                    print("В этом статусе пусто.")
                for item in rows:
                    print_item(item)

            case "0":
                save(catalog)
                print("Данные сохранены. До встречи!")
                break

            case _:
                print("Нет такой команды — выберите цифру из меню.")


if __name__ == "__main__":
    main()

