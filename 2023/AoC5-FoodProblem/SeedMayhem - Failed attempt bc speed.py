import os
import copy

seeds=[]
Mappings=[[],[],[],[],[],[],[]]
Ranges=[[],[],[],[],[],[],[]]
locationsList=[]
text=[]
line1 = ''
textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/SeedMapping.txt','r')
for line in textOpen:
    text.append(line)


def GetRanges(text):
    Ranges=[[],[],[],[],[],[],[]]
    count=-1
    mappingCount=-1
    for line in text:
        count+=1
        match line[:-2]:
            case 'seed-to-soil map':
                mappingCount=0
                print(0)
            case 'soil-to-fertilizer map':
                mappingCount=1                
                print(1)
            case 'fertilizer-to-water map':
                mappingCount=2
                print(2)
            case 'water-to-light map':
                mappingCount=3
                print(3)
            case 'light-to-temperature map':
                mappingCount=4
                print(4)
            case 'temperature-to-humidity map':
                mappingCount=5
                print(5)
            case 'humidity-to-location map':
                mappingCount=6
                print(6)
        if (line!='\n' and line[-2:-1]!=':' and mappingCount>-1):
            Ranges[mappingCount].append(ExtractRange(line))
    
    return Ranges

def ExtractRange(line=str):
    number=''
    lineArray = []
    for n in line:
        print("Extract")
        if (n.isnumeric()):
            number=number+str(n)
        elif ((n==' ' or n=='\n') and number!=''):
            lineArray.append(int(number))
            number=''
    if (number!=''):
        lineArray.append(int(number))
    
    return lineArray

def RangeToMap(Ranges):    
    Mappings=[[],[],[],[],[],[],[]]
    count=-1
    for n in range(0,7):
        print("Finished one range")
        count+=1
        for ranges in Ranges[n]:
            print("Finished sub range "+str(count)+" out of "+str(len(Ranges[n])))
            for m in range(ranges[2]):
                Mappings[n].append([ranges[1]+m,ranges[0]+m])
    
    return Mappings

def MapSim(seeds,Mappings):
    list=[]
    count=-1
    for m in seeds:
        currentID=m
        count=-1
        for mapLists in Mappings:
            count+=1
            print(count)
            for pairs in mapLists:
                if (pairs[0]==currentID):
                    currentID=pairs[1]
                    break

        list.append(currentID)
    return list
        

Ranges = GetRanges(text)
print("Fin Range")
seeds=ExtractRange(text[0][7:-1])

list = MapSim(seeds,Mappings)
print(list)