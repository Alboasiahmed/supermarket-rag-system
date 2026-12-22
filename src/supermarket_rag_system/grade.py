import csv
import os

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.chat import answer, ask_openai
from supermarket_rag_system.db import connect

QUESTIONS = "data/eval/grade_questions.csv"
ANSWERS = "data/eval/answers_round4.csv"
COLUMNS = ["question", "source", "reply", "products", "products_ok", "reply_ok", "note"]


def load_questions(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def save_answers(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(COLUMNS)
        writer.writerows(rows)


def main():
    if os.path.exists(ANSWERS):
        print(f"{ANSWERS} already exists, so I stopped to keep your marks")
        return

    rows = []
    with connect() as conn:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        for row in load_questions(QUESTIONS):
            result = answer(conn, model, ask_openai, row["question"])
            names = [product["name"] for product in result["products"]]
            # the last three columns are empty, to be marked by hand
            rows.append(
                [row["question"], row["source"], result["reply"], " | ".join(names), "", "", ""]
            )

    save_answers(ANSWERS, rows)
    print(f"saved {len(rows)} answers to {ANSWERS}")


if __name__ == "__main__":
    main()
