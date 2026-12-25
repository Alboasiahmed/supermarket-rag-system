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


def test_each_cloudfront_visitor_has_their_own_limit(monkeypatch):
    monkeypatch.setattr(api, "connect", nullcontext)
    monkeypatch.setattr(api, "model", "fake model")
    monkeypatch.setattr(api, "answer", fake_answer)

    client = TestClient(api.app)
    question = {"question": "jeera"}

    # The same visitor, with a different port each time
    for number in range(10):
        headers = {"CloudFront-Viewer-Address": f"198.51.100.10:{5000 + number}"}
        response = client.post("/chat", json=question, headers=headers)
        assert response.status_code == 200

    headers = {"CloudFront-Viewer-Address": "198.51.100.10:6000"}
    response = client.post("/chat", json=question, headers=headers)
    assert response.status_code == 429

    headers = {"CloudFront-Viewer-Address": "198.51.100.20:5000"}
    response = client.post("/chat", json=question, headers=headers)
    assert response.status_code == 200