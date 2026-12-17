from supermarket_rag_system.db import connect

if __name__ == "__main__":
    with connect() as conn:
        conn.execute("UPDATE products SET embedding = NULL")
        print("Embeddings cleared")
