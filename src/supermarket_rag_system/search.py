import sys

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect


def search(conn, model, question, limit=5):
    question_embedding = model.encode(question)
    question_embedding = question_embedding.tolist()
    results = conn.execute("""SELECT barcode, name, price_cents, embedding <=> %s::vector AS distance
                                FROM products WHERE active
                                ORDER BY distance
                                LIMIT %s""", (question_embedding, limit)).fetchall()
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('usage: python -m supermarket_rag_system.search "your question"')
        sys.exit(1)

    question = sys.argv[1]

    with connect() as conn:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        results = search(conn, model, question)

    for barcode, name, price_cents, distance in results:
        print(f"{name}  ${price_cents / 100:.2f}  (distance {distance:.3f})")



    
