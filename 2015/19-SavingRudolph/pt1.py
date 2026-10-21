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
baseMolecule:str = ''
replacements:dict[str,list[str]] = {}
replacementCache:set[str] = set()

def ReadFile():
    global replacements
    global baseMolecule

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+) => (\w+)", line.replace('\n', '')):
                key = mat.group(1)
                if not replacements.__contains__(key):
                    replacements[key] = []
                replacements[key].append(mat.group(2))
            elif line == "\n":
                continue
            else:
                baseMolecule = line.replace('\n','')

def ReplaceById(value:str, OldString:str, start:int, end:int) -> str:
    return OldString[:start] + value + OldString[end:]

                
def FindReplacements():
    global replacements
    global replacementCache
    global baseMolecule
        
    for key in replacements:
        for newChemical in replacements[key]:
            if mat := re.finditer(rf"{key}",baseMolecule):
                for foundPlace in mat:
                    replacementCache.add(ReplaceById(newChemical,baseMolecule,foundPlace.start(), foundPlace.end()))
    print(len(replacementCache))




def Main():
    ReadFile()
    FindReplacements()

    

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()