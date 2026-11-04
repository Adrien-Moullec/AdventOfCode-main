import os 
import re
from Dimensions import Box
dir_path = os.path.dirname(os.path.realpath(__file__))


def ReadFileText() -> list[Box]:
    with open (str(os.path.dirname(os.path.realpath(__file__)))+"/Dimensions.txt",'r') as text:
        Val:list[Box] = []
        for line in text:
            if match := re.match(r"(\d+)x(\d+)x(\d+)",line):
                Val.append(Box(int(match.group(1)), int(match.group(2)), int(match.group(3))))
        return Val

def FindSmallestArea(box:Box) -> int:
    smallest = box.l*box.w
    if ((box.l*box.h)<smallest):
        smallest=box.l*box.h
    if ((box.w*box.h)<smallest):
        smallest=box.w*box.h
    return smallest

def FindSmallestPerimeter(box:Box) -> float:
    smallest = box.l+box.w
    if (box.l+box.h)<smallest:
        smallest=box.l+box.h
    if (box.w+box.h)<smallest:
        smallest=box.w+box.h
    return 2 * smallest

def CalculateBoxArea(box:Box) -> int:
    return 2 * ((int(box.l)*int(box.w)) + (int(box.l)*int(box.h)) + (int(box.h)*int(box.w)))

def CalculateRibbonArea(box:Box) -> int:
    return (box.l * box.w * box.h) + FindSmallestPerimeter(box)

if __name__ == "__main__": # pt1: 1588178, pt2: 3783758
    sumArea=0
    inp = input("Pt1 or 2: ")
    if inp == str(1):
        for box in ReadFileText():
            sumArea += CalculateBoxArea(box) + FindSmallestArea(box)
    else:
        if inp != str(2):
            print("2 by default")
        for box in ReadFileText():
            sumArea += CalculateRibbonArea(box)
    print(sumArea)