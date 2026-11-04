from Apt15x1 import GetFloorNumber

def test_GetFloorNumber():
    assert GetFloorNumber("(((") == 3
    assert GetFloorNumber("))))") == -4
    assert GetFloorNumber("((()))") == 0