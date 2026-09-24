import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json

dir_path = os.path.dirname(os.path.realpath(__file__))
dataObjects = []
globalSum = 0

def ReadFile():
    with open (str(dir_path)+"/input.json",'r') as text:
        data = json.load(text)
        print(TryIterateThroughData(data))

def TryIterateThroughData(data) -> int:
    global globalSum

    if isinstance(data, dict):

        if "red" in data or "red" in data.values():
            return 0
        return sum([TryIterateThroughData(n) for n in data.values()])
            
    elif isinstance(data, list):
        return sum([TryIterateThroughData(n) for n in data])

    elif isinstance(data, str):
        if data.isnumeric():
            return int(data)

    elif isinstance(data, int):
        return data

    return 0
    
    
        

def Main(): # 9782, 15452 too low, 115394 too high
    ReadFile()

if __name__ == "__main__":
    Main()