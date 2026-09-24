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
correctSueInfo:dict[str,int] = {}
AuntSueDict:dict[int,dict[str,int]] = {}

def ReadFile():
    global correctSueInfo
    global AuntSueDict

    with open (str(dir_path)+"/AuntSueInfo.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+): (\d+)", line):
                correctSueInfo[str(mat.group(1))] = int(mat.group(2))

    with open (str(dir_path)+"/ListOfAuntSues.txt",'r') as text:
        for line in text:
            if mat := re.match(r"Sue (\d+): (.+)", line):
                addToSue:dict[str,int] = {}
                for n in mat.group(2).replace(" ", "").split(","):
                    if nextMatch := re.match(r"(\w+):(\d+)", n):
                        addToSue[str(nextMatch.group(1))] = int(nextMatch.group(2))
                AuntSueDict[int(mat.group(1))] = addToSue
# Pt2: Check specific entries
def CheckInfo(num:int, trait:str) -> bool:
    global correctSueInfo
    global AuntSueDict

    if trait=="cats" or trait=="trees":
        return correctSueInfo[trait] < AuntSueDict[num][trait]
    if trait=="pomeranians" or trait=="goldfish":
        return correctSueInfo[trait] > AuntSueDict[num][trait]

    return correctSueInfo[trait] == AuntSueDict[num][trait]


def FindSue():
    global correctSueInfo
    global AuntSueDict

    for num in AuntSueDict:
        isAunt : bool = True
        for trait in AuntSueDict[num]:
            if CheckInfo(num, trait) == False:
                isAunt = False
        if isAunt: print(num)


def Main():
    global correctSueInfo
    global AuntSueDict

    ReadFile()
    FindSue()

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()