import sqlite3

DB_FILENAME = "blog.db"

create_table_users = """\
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(30) NOT NULL,
    email VARCHAR(150),
    full_name VARCHAR(100) NOT NULL DEFAULT ''
);
"""


def init_db() -> None:
    conn = sqlite3.connect(DB_FILENAME)
    cur = conn.cursor()

    cur.execute("SELECT 1, 2, 3;")
    print(cur.fetchone())

    cur.execute("SELECT 2 + 3;")
    print(cur.fetchone())

    conn.execute(create_table_users)


def insert_values() -> None:
    conn = sqlite3.connect(DB_FILENAME)
    users = [
        # username, email, full_name
        ("andy", "andy@ya.ru", "andy warhall"),
        ("john", "john@gmail.com", "john"),
        ("ivan", None, ""),
    ]

    conn.executemany(
        "INSERT INTO users (username, email, full_name) VALUES (?, ?, ?)", users
    )
    conn.commit()

    conn.close()
    print("Inserted values")


def show_users():
    conn = sqlite3.connect(DB_FILENAME)

    cur = conn.cursor()
    cur.execute("SELECT * FROM users;")
    for row in cur:
        print(row)


def main() -> None:
    # init_db()
    # insert_values()
    show_users()


if __name__ == "__main__":
    main()
