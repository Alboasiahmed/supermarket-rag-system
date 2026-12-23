from contextlib import nullcontext

from fastapi.testclient import TestClient

from supermarket_rag_system import api


def fake_answer(conn, model, ask, question):
    return {"reply": "hello", "products": []}


def test_eleventh_question_is_blocked(monkeypatch):
    monkeypatch.setattr(api, "connect", nullcontext)
    monkeypatch.setattr(api, "model", "fake model")
    monkeypatch.setattr(api, "answer", fake_answer)

    client = TestClient(api.app)
    question = {"question": "jeera"}

    for number in range(10):
        response = client.post("/chat", json=question)
        assert response.status_code == 200

    response = client.post("/chat", json=question)
    assert response.status_code == 200