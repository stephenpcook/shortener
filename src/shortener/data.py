from sqlite3 import Connection, connect


def init_db(conn: Connection):
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS urls(short_name TEXT PRIMARY KEY, url TEXT)"
    )
    conn.commit()


def add_url(conn: Connection, short_name: str, url: str):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO urls (short_name, url) VALUES (?, ?)", (short_name, url)
    )
    conn.commit()


def add_urls(conn: Connection, url_dict: dict[str, str]):
    for key, value in url_dict.items():
        add_url(conn, key, value)


def get_urls(conn: Connection) -> list[tuple[str, str]]:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM urls")
    return cursor.fetchall()


def display_urls(conn: Connection):
    print(get_urls(conn))


def get_connection(db_path: str = "shortener.db") -> Connection:
    conn = connect(db_path)
    init_db(conn)
    return conn


def main():
    connection = get_connection()
    init_db(connection)
    url_dict = {"foo": "https://www.example.org"}
    add_urls(connection, url_dict)
    display_urls(connection)


if __name__ == "__main__":
    main()
