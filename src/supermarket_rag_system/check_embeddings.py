from supermarket_rag_system.db import connect

if __name__ == "__main__":
    with connect() as conn:
        row = conn.execute("SELECT COUNT(embedding) FROM products").fetchone()
        print(f"products with an embedding: {row[0]}")