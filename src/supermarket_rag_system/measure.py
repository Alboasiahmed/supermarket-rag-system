import time

from sentence_transformers import SentenceTransformer

from supermarket_rag_system.chat import USAGE, answer, ask_openai
from supermarket_rag_system.db import connect
from supermarket_rag_system.grade import QUESTIONS, load_questions

questions = load_questions(QUESTIONS)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
times = []

with connect() as conn:
    for row in questions:
        start = time.perf_counter()
        answer(conn, model, ask_openai, row["question"])
        times.append(time.perf_counter() - start)

cost = 0
with open(USAGE) as file:
    for line in file.readlines()[-len(questions):]:
        cost += float(line.split(",")[3])

print(f"average time: {sum(times) / len(times):.2f} seconds")
print(f"slowest time: {max(times):.2f} seconds")
print(f"cost per 100 questions: ${cost / len(questions) * 100:.3f}")