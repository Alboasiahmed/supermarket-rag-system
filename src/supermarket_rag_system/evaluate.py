import csv

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect
from supermarket_rag_system.metrics import recall_at_5, reciprocal_rank
from supermarket_rag_system.search import search

QUESTIONS = "data/eval/questions.csv"


def load_questions(path):
    questions = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            if row["barcodes"]:
                correct = set(row["barcodes"].split("|"))
                questions.append((row["question"], correct))
    return questions


def evaluate(conn, model, questions):
    recalls = []
    ranks = []
    for question, correct in questions:
        found = [row[0] for row in search(conn, model, question)]
        recalls.append(recall_at_5(found, correct))
        ranks.append(reciprocal_rank(found, correct))
    return sum(recalls) / len(recalls), sum(ranks) / len(ranks)


if __name__ == "__main__":
    questions = load_questions(QUESTIONS)

    with connect() as conn:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        recall, mrr = evaluate(conn, model, questions)

    print(f"questions scored: {len(questions)}")
    print(f"recall@5: {recall:.3f}")
    print(f"MRR: {mrr:.3f}")