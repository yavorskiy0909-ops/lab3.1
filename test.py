from models import MediaType, Status, User, UserProgress
from logic import Catalog

cat = Catalog()
book = cat.add_item(MediaType.BOOK, "Мастер и Маргарита", 1967, "Булгаков", pages=480)
user = User(name="Аня")
cat.set_progress(user, book.id, Status.DONE, rating=9) 

assert book.describe().endswith("480 стр.")
assert cat.find("маргарит")[0].id == book.id
assert cat.user_items(user, Status.DONE)[0][0] is book
print("Все проверки пройдены")
