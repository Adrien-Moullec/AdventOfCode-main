import os
import copy

totalRaceTimes=[]
totalRaceDistances=[]
text=[]
textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/BoatRaces.txt','r').readlines()
for line in textOpen:
    text.append(line.replace('\n',''))

def ExtractRange(line=str):
    number=''
    lineArray = []
    for n in line:
        #print("Extract")
        if (n.isnumeric()):
            number=number+str(n)
        elif ((n==' ' or n=='\n') and number!=''):
            lineArray.append(int(number))
            number=''
    if (number!=''):
        lineArray.append(int(number))
    
    return lineArray

def FindValues(raceTimes=[],raceDist=[]):
    list=[]
    for n in range(0,len(raceTimes)):
        list.append(0)
        for time in range(1,raceTimes[n]):
            if (time*(raceTimes[n]-time)>raceDist[n]):
                list[n]+=1
    return list






totalRaceTimes = ExtractRange(text[0][5:])
totalRaceDistances = ExtractRange(text[1][10:])


finalList = FindValues(totalRaceTimes,totalRaceDistances)
print(finalList)
