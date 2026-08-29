from bug_oracle.omens import Omens


def test_omens_draw_returns_correct_count():
    result = Omens.draw(3)
    assert len(result) == 3


def test_omens_draw_has_required_keys():
    result = Omens.draw(1)
    assert "text" in result[0]
    assert "severity" in result[0]


def test_omens_draw_severity_is_valid():
    valid = {"minor", "moderate", "severe", "catastrophic"}
    result = Omens.draw(10)
    for o in result:
        assert o["severity"] in valid


def test_omens_draw_text_not_empty():
    result = Omens.draw(5)
    for o in result:
        assert len(o["text"]) > 5


def test_good_omen_returns_string():
    omen = Omens.good_omen()
    assert isinstance(omen, str)
    assert len(omen) > 5


def test_good_omen_varies():
    results = {Omens.good_omen() for _ in range(50)}
    assert len(results) >= 2
