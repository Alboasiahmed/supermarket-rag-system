from supermarket_rag_system import chat

PRODUCTS = [
    ("111", "BASMATI RICE 5kg", 899),
    ("222", "JEERA 100g", 129),
]


def test_picks_chosen_product():
    chosen = chat.pick_products(PRODUCTS, ["222"])

    assert chosen == [("222", "JEERA 100g", 129)]


def test_drops_invented_barcode():
    chosen = chat.pick_products(PRODUCTS, ["999"])

    assert chosen == []


def fake_search(conn, model, question):
    return PRODUCTS


def broken_ask(question, products):
    raise RuntimeError("model is down")


def test_fallback_when_model_fails(monkeypatch):
    monkeypatch.setattr(chat, "hybrid_search", fake_search)

    result = chat.answer(None, None, broken_ask, "jeera")

    assert result["reply"] == "Here is what I found"
    assert len(result["products"]) == 2