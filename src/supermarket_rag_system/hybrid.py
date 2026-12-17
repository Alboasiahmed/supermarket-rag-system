import sys

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect
from supermarket_rag_system.embedding import SYNONYMS, expand_question, load_synonyms
from supermarket_rag_system.keyword_search import keyword_search, typo_search
from supermarket_rag_system.search import search


def merge(lists):
    scores = {}
    for barcodes in lists:
        for position, barcode in enumerate(barcodes, start=1):
            scores[barcode] = scores.get(barcode, 0) + 1 / (60 + position)
    return sorted(scores, key=scores.get, reverse=True)

def hybrid_search(conn, model, question, limit=5):
    groups = load_synonyms(SYNONYMS)
    results = [
        search(conn, model, expand_question(question, groups), limit=20),
        keyword_search(conn, question, limit=20),
        typo_search(conn, question, limit=20),
    ]

    products = {}
    lists = []
    for rows in results:
        lists.append([row[0] for row in rows])
        for barcode, name, price_cents, _ in rows:
            products[barcode] = (barcode, name, price_cents)

    return [products[barcode] for barcode in merge(lists)[:limit]]


if __name__ == "__main__":
    question = sys.argv[1]

    with connect() as conn:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        results = hybrid_search(conn, model, question)

    for barcode, name, price_cents in results:
        print(f"{name}  ${price_cents / 100:.2f}")