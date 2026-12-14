from supermarket_rag_system.metrics import recall_at_5, reciprocal_rank


def test_two_of_three_found():
    found = ["a", "b", "c", "d", "e"]
    correct = {"a", "c", "z"}
    assert recall_at_5(found, correct) == 2 / 3

def test_found_all():
    found = ["a", "b", "c", "d", "e"]
    correct = {"a", "b", "c", "d", "e", "f", "g", "h"}
    assert recall_at_5(found, correct) == 5 / 5

def test_first_hit_in_second_place():
    assert reciprocal_rank(["a", "b", "c"], {"b", "c"}) == 1 / 2

def test_no_hit():
    assert reciprocal_rank(["a", "b", "c"], {"z"}) == 0