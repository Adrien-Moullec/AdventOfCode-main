import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json

dir_path = os.path.dirname(os.path.realpath(__file__))
globalSum = 0

def ReadFile():
    with open (str(dir_path)+"/input.json",'r') as text:
        data = json.load(text)
        TryIterateThroughData(data)

def TryAddToGlobalSum(val:str|int):
    global globalSum
    if isinstance(val, str):
        if val.isnumeric():
            globalSum += int(val)
    else:
        globalSum += val


def TryIterateThroughData(data):
    if isinstance(data, dict):
        for key, val in data.items():
            if str(key).isnumeric():
                print("ADD "+key)
                TryAddToGlobalSum(str(key))
            TryIterateThroughData(val)
    elif isinstance(data, list):
        for n in data:
            TryIterateThroughData(n)
    elif isinstance(data, int|str):
        TryAddToGlobalSum(data)
    
        

def Main():
    start = ReadFile()
    print(globalSum)

if __name__ == "__main__":
    Main()