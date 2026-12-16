from supermarket_rag_system.hybrid import merge


def test_product_in_both_lists_comes_first():
    assert merge([["a", "b"], ["b", "c"]]) == ["b", "a", "c"]


def test_empty_list_is_ignored():
    assert merge([[], ["x", "y"]]) == ["x", "y"]