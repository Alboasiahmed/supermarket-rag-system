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
    assert response.status_code == 429


def test_each_visitor_has_their_own_limit(monkeypatch):
    monkeypatch.setattr(api, "connect", nullcontext)
    monkeypatch.setattr(api, "model", "fake model")
    monkeypatch.setattr(api, "answer", fake_answer)

    client = TestClient(api.app)
    question = {"question": "jeera"}

    # The same visitor, with a different fake address in front each time
    for number in range(10):
        headers = {"X-Forwarded-For": f"203.0.113.{number}, 198.51.100.10"}
        response = client.post("/chat", json=question, headers=headers)
        assert response.status_code == 200

    headers = {"X-Forwarded-For": "203.0.113.99, 198.51.100.10"}
    response = client.post("/chat", json=question, headers=headers)
    assert response.status_code == 429

    headers = {"X-Forwarded-For": "198.51.100.20"}
    response = client.post("/chat", json=question, headers=headers)
    assert response.status_code == 200