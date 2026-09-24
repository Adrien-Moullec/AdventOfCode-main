import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json

dir_path = os.path.dirname(os.path.realpath(__file__))
dictionary:dict[tuple[str,str],int] = {}
peopleSet = set()

def ReadFile():
    global dictionary
    global peopleSet

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+).",line):
                dictionary[str(mat.group(1)), str(mat.group(4))] = int(mat.group(3)) * (1 if str(mat.group(2)) == "gain" else -1)
                peopleSet.add(str(mat.group(1)))
                peopleSet.add(str(mat.group(4)))
                print(dictionary)

        # Pt2 addition
        for n in peopleSet:
            dictionary["You",n] = 0
            dictionary[n,"You"] = 0
        peopleSet.add("You")

def GetSatisfactionScore(plan:list[str]) -> int:
    global dictionary
    return sum([(dictionary[plan[n],plan[(n-1)%len(plan)]] + dictionary[plan[n],plan[(n+1)%len(plan)]]) for n in range(len(plan))])

def CheckLists():
    global dictionary

    largestSatisfaction = 0
    people = [n for n in peopleSet]

    for tablePlan in itertools.permutations(people):       
        satisfaction:int = GetSatisfactionScore([n for n in tablePlan])
        if satisfaction > largestSatisfaction:
            largestSatisfaction = satisfaction
    print(largestSatisfaction)

def Main():
    global dictionary
    ReadFile()
    CheckLists()

if __name__ == "__main__":
    Main()