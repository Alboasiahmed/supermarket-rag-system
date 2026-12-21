from fastapi import FastAPI
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer

from supermarket_rag_system.chat import answer, ask_openai
from supermarket_rag_system.db import connect

app = FastAPI()

class Message(BaseModel):
    question: str = Field(max_length=300)

model = None

def get_model():
    global model
    if model is None:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return model

@app.post("/chat")
def chat(body: Message):
    with connect() as conn:
        return answer(conn, get_model(), ask_openai, body.question)