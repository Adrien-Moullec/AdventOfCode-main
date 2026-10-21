import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json
from collections import namedtuple

from itertools import product
from typing import overload, Literal

dir_path = os.path.dirname(os.path.realpath(__file__))
grid:list[list[int]] = []

def ReadFile():
    global grid

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            grid.append([GetBinary(n) for n in line.replace("\n","")])
        SetCornersOn()

def GetBinary(inp:str) -> int:
    return 1 if inp == '#' else 0

# pt2: Corners stay on forever
def SetCornersOn():
    global grid

    grid[0][0] = 1
    grid[0][99] = 1
    grid[99][0] = 1
    grid[99][99] = 1

def GetNeighbourCount(id1:int, id2:int) -> int:
    global grid
    TotalNeighbours:int = 0
    for n in range(-1,2): 
        for m in range(-1,2):
            if not (id1 + n > 99 or id2 + m > 99 or id1 + n < 0 or id2 + m < 0) and not (n==0 and m==0):
                if grid[id1+n][id2+m] == 1:
                    TotalNeighbours += 1
    return TotalNeighbours

def GetOnOff(turnedOn:int, id1:int, id2:int) -> int:
    neighourCount = GetNeighbourCount(id1, id2)
    if turnedOn == 1:
        if neighourCount == 2 or neighourCount == 3:
            return 1
        return 0
    else:
        if neighourCount == 3:
            return 1
        return 0

def NextIteration():
    global grid

    newGrid:list[list[int]] = []
    for lineId in range(len(grid)):
        newGrid.append([GetOnOff(grid[lineId][n], lineId, n) for n in range(len(grid[0]))])
    grid = newGrid
    SetCornersOn()

def CountLights() -> int:
    return sum([n for line in grid for n in line])

def Main():
    ReadFile()
    for n in range(100):
        NextIteration()
        print(CountLights())

    

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()