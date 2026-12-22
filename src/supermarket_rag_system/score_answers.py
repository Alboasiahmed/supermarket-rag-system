import csv

ANSWERS = "data/eval/answers_round4.csv"


def load_answers(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def count_passed(rows):
    passed = 0
    for row in rows:
        if row["products_ok"] == "y" and row["reply_ok"] == "y":
            passed += 1
    return passed


def count_marks(rows, column):
    total = 0
    for row in rows:
        if row[column] == "y":
            total += 1
    return total


if __name__ == "__main__":
    rows = load_answers(ANSWERS)
    practice = [row for row in rows if row["source"] == "practice"]
    new = [row for row in rows if row["source"] == "new"]

    print(f"passed: {count_passed(rows)} of {len(rows)}")
    print(f"products ok: {count_marks(rows, 'products_ok')} of {len(rows)}")
    print(f"reply ok: {count_marks(rows, 'reply_ok')} of {len(rows)}")
    print(f"practice passed: {count_passed(practice)} of {len(practice)}")
    print(f"new passed: {count_passed(new)} of {len(new)}")
