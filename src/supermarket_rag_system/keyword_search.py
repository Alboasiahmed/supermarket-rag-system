import sys

from supermarket_rag_system.db import connect

def keyword_search(conn, question):
    results = conn.execute("""SELECT barcode, name, price_cents, ts_rank(to_tsvector('english', name),
                                plainto_tsquery('english', %s)) AS score
                                FROM products WHERE active AND to_tsvector('english', name) @@ plainto_tsquery('english', %s)
                                ORDER BY score DESC, barcode
                                LIMIT 5""",(question, question)).fetchall()
    return results


if __name__ == "__main__":
    question = sys.argv[1]

    with connect() as conn:
        results = keyword_search(conn, question)

    for barcode, name, price_cents, score in results:
        print(f"{name}  ${price_cents / 100:.2f}  (score {score:.3f})")
    print(f"{len(results)} found")