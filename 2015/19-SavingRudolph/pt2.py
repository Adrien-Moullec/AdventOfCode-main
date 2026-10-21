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
reverseReplacement:dict[str,str] = {}

def ReadFile():
    global reverseReplacement
    global baseMolecule

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+) => (\w+)", line.replace('\n', '')):
                reverseReplacement[mat.group(2)] = mat.group(1)
            elif line == "\n":
                continue
            else:
                baseMolecule = line.replace('\n','')

def ReplaceById(value:str, OldString:str, start:int, end:int) -> str:
    global reverseReplacement
    return OldString[:start] + reverseReplacement[value] + OldString[end:]

                
def ReverseEngineer():
    global reverseReplacement
    global baseMolecule

    currentString:str = baseMolecule
    count:int = 0
    while (currentString!="e"):
        count+=1
        longest:str = max([n for n in reverseReplacement if n in currentString], key=len)
        substr = re.search(rf"({longest})", currentString)
        if substr != None:
            print("Replace "+str(longest))
            currentString = ReplaceById(longest, currentString, substr.start(0), substr.end(0))
    print(count)




def Main():
    ReadFile()
    ReverseEngineer()

    

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()