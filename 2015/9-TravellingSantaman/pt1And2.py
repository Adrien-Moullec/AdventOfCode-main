import os
import re
from functools import partial
from tqdm import tqdm
import itertools

dir_path = os.path.dirname(os.path.realpath(__file__))
PathsDict:dict[str, dict[str,int]] = {}

def ReadFile() -> list[str]:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

def ReadInput(input:str) -> tuple[str,str,int]:
    if value:=re.match(r"(\w+) to (\w+) = (\d+)", input):
        PathsDict[city1 := str(value.group(1))] = {}        
        PathsDict[city2 := str(value.group(2))] = {}
        return (
            city1,
            city2,
            int(value.group(3))
        )
    return "","",5

def SetDictionary(vals:tuple[str,str,int]):
    global PathsDict

    PathsDict[vals[0]][vals[1]] = vals[2]
    PathsDict[vals[1]][vals[0]] = vals[2]

def GetPlanDistance(plan:list[str]) -> int:
    global PathsDict
    dist:int = 0
    for item in range(len(plan)-1):
        dist += PathsDict[plan[item]][plan[item+1]]
    return dist


def GreedyFind():
    global PathsDict

    quickestPlan:list[str] = []
    smallestDist:int = 9999999

    length = [n for n in PathsDict]
    for travelPlan in itertools.permutations(length):       
        dist:int = GetPlanDistance(plan := [n for n in travelPlan])
        if dist < smallestDist:
            smallestDist = dist
            quickestPlan = plan
    print(quickestPlan)
    print(smallestDist)

def GreedyFindLongestRoute():
    global PathsDict

    longestPlan:list[str] = []
    largestDist:int = 0

    length = [n for n in PathsDict]
    for travelPlan in itertools.permutations(length):       
        dist:int = GetPlanDistance(plan := [n for n in travelPlan])
        if dist > largestDist:
            largestDist = dist
            longestPlan = plan
    print(longestPlan)
    print(largestDist)


def Main():
    global PathsDict

    paths:list[tuple[str,str,int]] = [ReadInput(n.replace('\n', '')) for n in ReadFile()]
    for cityPair in paths: SetDictionary(cityPair)

    GreedyFindLongestRoute()
    

if __name__ == "__main__":
    Main()