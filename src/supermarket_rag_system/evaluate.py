import csv

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect
from supermarket_rag_system.embedding import SYNONYMS, expand_question, load_synonyms
from supermarket_rag_system.hybrid import hybrid_search
from supermarket_rag_system.keyword_search import keyword_search, typo_search
from supermarket_rag_system.metrics import recall_at_5, reciprocal_rank
from supermarket_rag_system.search import search

QUESTIONS = "data/eval/questions.csv"
METHODS = ["meaning", "keyword", "typo", "hybrid"]


def load_questions(path):
    questions = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            if row["barcodes"]:
                correct = set(row["barcodes"].split("|"))
                questions.append((row["question"], correct))
    return questions


def run_search(method, conn, model, question):
    if method == "meaning":
        groups = load_synonyms(SYNONYMS)
        return search(conn, model, expand_question(question, groups))
    if method == "keyword":
        return keyword_search(conn, question)
    if method == "typo":
        return typo_search(conn, question)
    return hybrid_search(conn, model, question)


def evaluate(method, conn, model, questions):
    recalls = []
    ranks = []
    for question, correct in questions:
        found = [row[0] for row in run_search(method, conn, model, question)]
        recalls.append(recall_at_5(found, correct))
        ranks.append(reciprocal_rank(found, correct))
    return sum(recalls) / len(recalls), sum(ranks) / len(ranks)


if __name__ == "__main__":
    questions = load_questions(QUESTIONS)
    print(f"questions scored: {len(questions)}")

    with connect() as conn:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        for method in METHODS:
            recall, mrr = evaluate(method, conn, model, questions)
            print(f"{method}: recall@5 {recall:.3f}, MRR {mrr:.3f}")