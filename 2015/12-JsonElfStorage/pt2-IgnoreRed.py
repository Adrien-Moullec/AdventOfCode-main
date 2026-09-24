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

def ReadFile():
    with open (str(dir_path)+"/input.json",'r') as text:
        data = json.load(text)
        print("FINAL = "+str(TryIterateThroughData(data)[0]))
    

def TryIterateThroughData(data) -> tuple[int,bool]:

    if isinstance(data, dict):
        count=0

        for key in data:
            val = TryIterateThroughData(data[key])
            val2 = TryIterateThroughData(key)

            if data[key]=="red" or key=="red" or not val[1] or not val2[1]:
                return 0, False
            else:
                count += val[0] + val2[0]

        return count, True
            
    elif isinstance(data, list):
        count = 0
        countValueInDictionary = True

        for n in data:
            val = TryIterateThroughData(n)
            if not val[1]:
                countValueInDictionary = False
            count += val[0]

        return count, countValueInDictionary

    elif isinstance(data, str):
        if data.isnumeric():
            return int(data), True
        elif data == "red":
            return 0, False

    elif isinstance(data, int):
        return data, True

    else:
        print("Value type not accounted for.")
    
    return 0, True
    
        

def Main(): # 9782, 15452 too low
    ReadFile()

if __name__ == "__main__":
    Main()