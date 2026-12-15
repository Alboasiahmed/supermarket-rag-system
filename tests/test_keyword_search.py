from supermarket_rag_system.db import connect
from supermarket_rag_system.keyword_search import keyword_search, typo_search
from supermarket_rag_system.load_db import load_products


def make_product():
    return [{"barcode": "TEST-K", "name": "zorblax masala", "price_cents": 100}]


def test_keyword_search_finds_exact_word():
    conn = connect()
    try:
        load_products(conn, make_product())
        found = [row[0] for row in keyword_search(conn, "zorblax")]
        assert "TEST-K" in found
    finally:
        conn.rollback()
        conn.close()


def test_typo_search_finds_misspelling():
    conn = connect()
    try:
        load_products(conn, make_product())
        found = [row[0] for row in typo_search(conn, "zorblex")]
        assert "TEST-K" in found
    finally:
        conn.rollback()
        conn.close()