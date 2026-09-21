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
        data:dict|list = json.load(text)
        print("START")
        TryIterateList(data)
        print("DONE")

def TryIterateList(data:dict|list|str):
    global globalSum
        

def Main():
    start = ReadFile()

if __name__ == "__main__":
    Main()