import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json
from collections import namedtuple

Stats = namedtuple("Stats", ["velocity", "flightTime", "groundTime"])
class RaceInfo:
    distance:int = 0
    currentStateTime:int = 0
    isFlying:bool = True
    points:int = 0

dir_path = os.path.dirname(os.path.realpath(__file__))
reindeerStats:dict[str,Stats] = {}
reindeerRaceInfo:dict[str,RaceInfo] = {}     

def ReadFile():
    global reindeerStats
    global reindeerRaceInfo

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds.",line):
                reindeerStats[mat.group(1)] = Stats(int(mat.group(2)),int(mat.group(3)),int(mat.group(4)))    
    for statKey in reindeerStats:
        reindeerRaceInfo[statKey] = RaceInfo()

def NextReindeerSecond(id:str):
    global reindeerStats
    global reindeerRaceInfo

    RS = reindeerStats[id]
    (RRI := reindeerRaceInfo[id]).currentStateTime += 1
    if RRI.isFlying:
        RRI.distance += RS.velocity
        if RRI.currentStateTime == RS.flightTime:
            RRI.isFlying = False
            RRI.currentStateTime = 0
    else:
        if RRI.currentStateTime == RS.groundTime:
            RRI.isFlying = True
            RRI.currentStateTime = 0

def AwardNextPoint():
    global reindeerRaceInfo
    bestR:str = ""
    bestD:int = 0
    allReind:list[str] = []

    for key in reindeerRaceInfo:
        if (dist := reindeerRaceInfo[key].distance) > bestD:
            bestD = dist
            bestR = key
            allReind = []
        elif (dist := reindeerRaceInfo[key].distance) == bestD:
            allReind.append(key)

    for n in allReind:
        reindeerRaceInfo[n].points += 1

    reindeerRaceInfo[bestR].points += 1
        


def Race(totalTime:int):
    global reindeerStats
    global reindeerRaceInfo

    currentSecond:int = 0

    while currentSecond <= totalTime:
        currentSecond += 1
        for statKey in reindeerStats:
            NextReindeerSecond(statKey)
        AwardNextPoint()
        
        


def Main():
    global reindeerStats
    global reindeerRaceInfo

    ReadFile()
    Race(2503)
    print(max([reindeerRaceInfo[n].points for n in reindeerRaceInfo]))

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()