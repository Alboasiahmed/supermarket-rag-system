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


def test_messages_include_store_facts():
    messages = chat.build_messages("what time do you close", PRODUCTS)

    assert "Store facts" in messages[0]["content"]


def test_messages_include_today():
    messages = chat.build_messages("what time do you close", PRODUCTS)

    assert "Today is" in messages[0]["content"]


def fake_search(conn, model, question, limit=5):
    return PRODUCTS


def broken_ask(question, products):
    raise RuntimeError("model is down")


def test_fallback_when_model_fails(monkeypatch):
    monkeypatch.setattr(chat, "hybrid_search", fake_search)

    result = chat.answer(None, None, broken_ask, "jeera")

    assert result["reply"] == "Here is what I found"
    assert len(result["products"]) == 2


def many_products(conn, model, question, limit=5):
    return PRODUCTS * 5


def test_never_shows_more_than_five(monkeypatch):
    monkeypatch.setattr(chat, "hybrid_search", many_products)

    result = chat.answer(None, None, broken_ask, "jeera")

    assert len(result["products"]) == 5


def test_finds_price_limit():
    assert chat.find_max_price("rice under 5") == 500


def test_finds_other_phrases():
    assert chat.find_max_price("atta below 3") == 300
    assert chat.find_max_price("oil less than 4") == 400
    assert chat.find_max_price("tea cheaper than 2") == 200


def test_finds_price_with_symbol_and_decimals():
    assert chat.find_max_price("oil under $2.50") == 250


def test_weight_is_not_a_price():
    assert chat.find_max_price("rice under 5kg") is None


def test_no_price_limit():
    assert chat.find_max_price("do you have flour") is None


def test_price_limit_keeps_only_cheap_products(monkeypatch):
    monkeypatch.setattr(chat, "hybrid_search", fake_search)

    # broken_ask makes the answer show the filtered products as they are
    result = chat.answer(None, None, broken_ask, "rice under 5")

    assert len(result["products"]) == 1
    assert result["products"][0]["barcode"] == "222"


def test_wants_cheapest():
    assert chat.wants_cheapest("Cheapest atta") is True
    assert chat.wants_cheapest("do you have atta") is False


def test_cheapest_puts_low_price_first(monkeypatch):
    monkeypatch.setattr(chat, "hybrid_search", fake_search)

    result = chat.answer(None, None, broken_ask, "cheapest rice")

    assert result["products"][0]["barcode"] == "222"
    assert result["products"][1]["barcode"] == "111"

def test_count_cost():
    assert chat.count_cost(1_000_000, 0) == 0.75
    assert chat.count_cost(0, 1_000_000) == 4.50