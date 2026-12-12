from supermarket_rag_system.db import connect


def find_products(conn, word):
    sql = """
        SELECT barcode, name
        FROM products
        WHERE active AND name ILIKE %s
        ORDER BY name
    """
    return conn.execute(sql, (f"%{word}%",)).fetchall()


if __name__ == "__main__":
    word = input("What are you looking for? ").strip()

    if not word:
        print("type a word to search for")
    else:
        with connect() as conn:
            rows = find_products(conn, word)

        for barcode, name in rows:
            print(f"{barcode}  {name}")
        print(f"{len(rows)} found")