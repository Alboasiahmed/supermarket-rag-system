import sys

from supermarket_rag_system.db import connect


def keyword_search(conn, question, limit=5):
    results = conn.execute("""SELECT barcode, name, price_cents, ts_rank(to_tsvector('english', name),
                                plainto_tsquery('english', %s)) AS score
                                FROM products WHERE active AND to_tsvector('english', name) @@ plainto_tsquery('english', %s)
                                ORDER BY score DESC, barcode
                                LIMIT %s""", (question, question, limit)).fetchall()
    return results

def typo_search(conn, question, limit=5):
    results = conn.execute("""SELECT barcode, name, price_cents, strict_word_similarity(%s, name) AS score
                                FROM products
                                WHERE active AND strict_word_similarity(%s, name) > 0.3
                                ORDER BY score DESC, barcode
                                LIMIT %s""", (question, question, limit)).fetchall()
    return results

def print_results(title, results):
    print(f"--- {title}: {len(results)} found ---")
    for barcode, name, price_cents, score in results:
        print(f"{name}  ${price_cents / 100:.2f}  (score {score:.3f})")


if __name__ == "__main__":
    question = sys.argv[1]

    with connect() as conn:
        print_results("keyword", keyword_search(conn, question))
        print_results("typo", typo_search(conn, question))