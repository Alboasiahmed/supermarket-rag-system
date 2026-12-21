from fastapi import FastAPI
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect
from supermarket_rag_system.hybrid import hybrid_search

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
        result = hybrid_search(conn, get_model(), body.question)
        return [
            {"barcode": barcode, "name": name, "price": price_cents / 100}
            for barcode, name, price_cents in result
            ]
