from multimethod import multimethod

@multimethod
def Power(val: int, pow: int) -> int:
    # SOMETHING SOMETHING
    return val ** pow

@Power.register # type: ignore[attr-defined]
def _(val: int) -> int:
    return val ** 2

def test_Square():
    assert Power(2) == 4
    assert Power(-5) == 25
    assert Power(0) == 0

def test_Power():
    assert Power(3, 2) == 9
    assert Power(3, 3) == 27
    assert Power(0,0) == 1
