from Wrap15 import ReadFileText, FindSmallestArea, CalculateBoxArea # pt1
from Wrap15 import CalculateRibbonArea, FindSmallestPerimeter # pt2
from Dimensions import Box

def test_GetLinesOfText():
    boxes:list[Box] = ReadFileText()

    assert boxes[0].l == 3
    assert boxes[0].w == 11
    assert boxes[0].h == 24
    
    assert boxes[11].l == 13
    assert boxes[11].w == 29
    assert boxes[11].h == 10

    assert boxes[999].l == 14
    assert boxes[999].w == 6
    assert boxes[999].h == 11

# region pt1 functions
def test_FindSmallestArea():
    assert FindSmallestArea(Box(4,6,7)) == 24
    assert FindSmallestArea(Box(4,4,7)) == 16

def test_CalculateBoxArea():
    assert CalculateBoxArea(Box(5,5,5)) == 150
# endregion

# region pt2 functions
def test_CalculateRibbonArea():
    assert CalculateRibbonArea(Box(2,3,4)) == 34
    assert CalculateRibbonArea(Box(1,1,10)) == 14
    
def test_FindSmallestPerimeter():
    assert FindSmallestPerimeter(Box(2,3,4)) == 10
    assert FindSmallestPerimeter(Box(1,1,10)) == 4
# endregion