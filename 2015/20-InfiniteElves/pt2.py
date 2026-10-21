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
from functools import reduce

minimumPresents = 36000000
        
def factors(n) -> set:
    return set(reduce(
        list.__add__,
        ([i, n//i] for i in range(1, int(n**0.5) + 1) if n % i == 0)))

def SumOfPresentsToHouse(houseId:int):
    return sum([n for n in factors(houseId) if houseId <= n*50]) * 11

def Main():
    count = 0
    highest=0
    while (True):
        count+=1
        if (sop := SumOfPresentsToHouse(count)) > minimumPresents:
            break
        if sop > highest:
            highest = sop
            print(highest)
    print(count)

if __name__ == "__main__":
    Main()