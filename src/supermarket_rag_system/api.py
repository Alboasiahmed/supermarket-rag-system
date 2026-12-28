import os

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from supermarket_rag_system.chat import answer, ask_openai
from supermarket_rag_system.db import connect


def get_visitor_ip(request: Request):
    # Azure adds the visitor's address to the end. Visitors can fake the earlier ones.
    addresses = request.headers.get("X-Forwarded-For")
    if addresses is None:
        return get_remote_address(request)
    return addresses.split(",")[-1].strip()

# The website that is allowed to call this API
WEBSITE_URL = os.getenv("WEBSITE_URL", "http://127.0.0.1:5500")

limiter = Limiter(key_func=get_visitor_ip)
app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[WEBSITE_URL],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

class Message(BaseModel):
    question: str = Field(max_length=300)

model = None

def get_model():
    global model
    if model is None:
        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return model

@app.post("/chat")
@limiter.limit("10/minute")
def chat(request: Request, body: Message):
    with connect() as conn:
        return answer(conn, get_model(), ask_openai, body.question)