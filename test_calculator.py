from second import subtract

def test_subtract():
    assert subtract(10, 4) == 6

def test_subtract_zero():
    assert subtract(5, 0) == 5

def test_subtract_negative():
    assert subtract(-2, 3) == -5