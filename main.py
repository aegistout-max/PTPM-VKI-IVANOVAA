import os

from src.database import DatabaseRepository
from src.parser import ForumParser

URL = "https://2ch.org/tes/"
FIXTURE = os.path.join("tests", "fixture.html")
DB_PATH = "comments.db"


def main():
    parser = ForumParser()
    posts = parser.parse_page(URL, FIXTURE)
    print("страница сохранена в", FIXTURE)

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    chosen = []
    for post in posts:
        if len(post["name"]) > 256 or len(post["message"]) > 8096:
            continue
        chosen.append(post)
        if len(chosen) == 30:
            break

    db = DatabaseRepository(DB_PATH)
    parser.save_to_db(chosen, db)

    print("сохранено", len(chosen), "записей в", DB_PATH)
    row = db.get_by_id(2060199)
    if row is None:
        print("поста 2060199 на странице сейчас нет")
        return
    print(row["id"], row["name"])
    print(row["message"])


if __name__ == "__main__":
    main()
