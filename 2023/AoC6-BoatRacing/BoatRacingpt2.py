import os
import copy

totalRaceTimes=[]
totalRaceDistances=[]
text=[]
textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/BoatRaces.txt','r').readlines()
for line in textOpen:
    text.append(line.replace('\n',''))

def ExtractRange(line=str):
    lineX = ''
    for n in line:
        #print("Extract")
        if (n.isnumeric()):
            lineX=lineX+str(n)
    lineX=int(lineX)
    return lineX

def FindValues(raceTimes,raceDist):
    numberOfWays=0
    for time in range(1,raceTimes):
        if (time*(raceTimes-time)>raceDist):
            numberOfWays+=1
    return numberOfWays






totalRaceTime = ExtractRange(text[0][5:])
totalRaceDistance = ExtractRange(text[1][10:])

finalList = FindValues(totalRaceTime,totalRaceDistance)
print(finalList)
