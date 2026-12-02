from lib.participants  import participants

def test_return_one_participant():
    actual = participants(["Bart"])
    expected = "Bart"
    assert actual == expected

def test_return_empty_string():
    actual = participants("")
    expected = ""
    assert actual == expected

def test_returns_two_participants():
    actual = participants(["Bart", "Lisa"])
    expected = "Bart & Lisa"
    assert actual == expected

def test_returns_three_or_more_participants():
    actual = participants(["Bart", "Lisa", "Maggie"])
    expected = "Bart, Lisa & Maggie"
    assert actual == expected

def test_returns_four_or_more_participants():
    actual = participants(["Bart", "Lisa", "Maggie", "Marge"])
    expected = "Bart, Lisa, Maggie & Marge"
    assert actual == expected