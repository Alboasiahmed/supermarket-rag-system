from supermarket_rag_system.embedding import product_text, synonyms_for

GROUPS = [
    ["jeera", "cumin", "zeera"],
    ["dal", "lentils"],
]


def test_name_with_jeera_gets_cumin():
    assert synonyms_for("JEERA 100G", GROUPS) == ["cumin", "zeera"]


def test_name_with_no_match_gets_nothing():
    assert synonyms_for("SALT 1KG", GROUPS) == []


def test_dal_does_not_match_inside_dalda():
    assert synonyms_for("DALDA 1KG", GROUPS) == []


def test_text_has_name_and_synonyms():
    text = product_text("JEERA 100G", "", ["cumin", "zeera"])
    assert text == "JEERA 100G. cumin, zeera"


def test_text_is_just_the_name_without_extras():
    assert product_text("SALT 1KG", "", []) == "SALT 1KG"
