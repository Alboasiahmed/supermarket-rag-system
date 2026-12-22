from supermarket_rag_system.score_answers import count_marks, count_passed

ROWS = [
    {"products_ok": "y", "reply_ok": "y"},
    {"products_ok": "y", "reply_ok": "n"},
    {"products_ok": "n", "reply_ok": "n"},
]


def test_pass_needs_both_marks():
    assert count_passed(ROWS) == 1


def test_counts_one_column():
    assert count_marks(ROWS, "products_ok") == 2
    assert count_marks(ROWS, "reply_ok") == 1
