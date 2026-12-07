from supermarket_rag_system.db import connect
from supermarket_rag_system.load_stock import clean_stock, read_stock


def load_products(conn, products):
    sql =  """
            INSERT INTO products (barcode, name, price_cents)
            VALUES (%s, %s, %s)
            ON CONFLICT (barcode) DO UPDATE
            SET name = EXCLUDED.name,
            price_cents = EXCLUDED.price_cents,
            active = TRUE """

    for p in products:
        conn.execute(sql, (p["barcode"], p["name"], p["price_cents"]))

def deactivate_missing(conn, products):
    if not products:
        raise ValueError("no products to load; refusing to deactivate everything")
    barcodes = []
    sql = """
        UPDATE products
        SET active = FALSE
        WHERE active AND barcode <> ALL(%s)
    """
    for p in products:
        barcode = p["barcode"]
        barcodes.append(barcode)

    cursor = conn.execute(sql, (barcodes,))
    return cursor.rowcount


if __name__ == "__main__":
    rows = read_stock("data/raw/Stock.txt")
    products, skipped = clean_stock(rows)

    with connect() as conn:
        before = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        load_products(conn, products)
        deactivated = deactivate_missing(conn, products)
        after = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]

    added = after - before
    updated = len(products) - added
    print(f"added {added}, updated {updated}, deactivated {deactivated}, skipped {skipped}")


    
