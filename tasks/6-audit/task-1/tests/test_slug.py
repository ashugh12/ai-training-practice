from slug import slug


def test_spaces():
    assert slug("Hello  Big World") == "hello-big-world"


def test_one_word():
    assert slug("Hello") == "hello"
