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
containers:list[int] = []

def ReadFile():
    global containers

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            containers.append(int(line.replace("\n","")))


def Main():
    global possibleList

    ReadFile()
    possibleList = list(product([0,1], repeat=len(containers)))
    fits150LitreCount = 0
    shortestLength = 9999
    for binList in possibleList:
        value=sum([containers[n] for n in range(len(binList)) if binList[n] == 1])
        length = sum([1 for n in range(len(binList)) if binList[n] == 1])

        if value == 150:            
            if shortestLength > length:
                shortestLength = length
                fits150LitreCount = 0
            if length == shortestLength:
                fits150LitreCount += 1

    print(shortestLength)
    print(fits150LitreCount)

    

if __name__ == "__main__": # 1285 too high
    Main()