import pytest

from supermarket_rag_system.db import connect
from supermarket_rag_system.load_db import deactivate_missing, load_products


def make_products():
    return [
        {"barcode": "TEST-1", "name": "test rice", "price_cents": 250},
        {"barcode": "TEST-2", "name": "test dal", "price_cents": 400},
    ]


def test_loading_twice_adds_nothing():
    conn = connect()
    try:
        load_products(conn, make_products())
        load_products(conn, make_products())
        count = conn.execute(
            "SELECT COUNT(*) FROM products WHERE barcode LIKE 'TEST-%'"
        ).fetchone()[0]
        assert count == 2
    finally:
        conn.rollback()
        conn.close()


def test_missing_product_is_deactivated():
    conn = connect()
    try:
        load_products(conn, make_products())
        only_rice = [make_products()[0]]
        deactivate_missing(conn, only_rice)
        active = conn.execute(
            "SELECT active FROM products WHERE barcode = 'TEST-2'"
        ).fetchone()[0]
        assert active is False
    finally:
        conn.rollback()
        conn.close()


def test_empty_list_is_refused():
    with pytest.raises(ValueError):
        deactivate_missing(None, [])