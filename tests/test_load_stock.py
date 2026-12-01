from supermarket_rag_system.load_stock import clean_stock


def test_price_becomes_cents():
    rows = [
        {"Barcode": "111", "Description": "TEST RICE", "Sell": "6.99", "Inactive": "0"}
    ]
    products, skipped = clean_stock(rows)
    assert products[0]["price_cents"] == 699
    assert skipped == 0

def test_inactive_item_is_skipped():
    rows = [
            {"Barcode": "111", "Description": "TEST RICE", "Sell": "6.99", "Inactive": "1"}
        ]
    products, skipped = clean_stock(rows)
    assert products == []
    assert skipped == 1

def test_blank_name_is_skipped():
    rows = [
            {"Barcode": "111", "Description": "  ", "Sell": "6.99", "Inactive": "0"}
        ]
    products, skipped = clean_stock(rows)
    assert products == []
    assert skipped == 1

def test_barcode_spaces_are_removed():
    rows = [
                {"Barcode": " 111 ", "Description": "Test Rice", "Sell": "6.99", "Inactive": "0"}
            ]
    products, skipped = clean_stock(rows)
    assert products[0]["barcode"] == "111"
    assert skipped == 0
