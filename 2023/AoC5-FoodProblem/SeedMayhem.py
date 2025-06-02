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
        #print("Extract")
        if (n.isnumeric()):
            number=number+str(n)
        elif ((n==' ' or n=='\n') and number!=''):
            lineArray.append(int(number))
            number=''
    if (number!=''):
        lineArray.append(int(number))
    
    return lineArray
#1->0!!!
def RangeMappedToLocations(seeds,Ranges):
    list=[]
    for m in seeds:
        currentID=m
        count=-1
        for r in Ranges:
            for trio in r:
                if (currentID>=trio[1] and currentID<(trio[1]+trio[2])):
                    currentID=(currentID-trio[1])+trio[0]
                    break
        list.append(currentID)
    return list
            
        

Ranges = GetRanges(text)
print("Fin Range")
seeds=ExtractRange(text[0][7:-1])
list=RangeMappedToLocations(seeds,Ranges)
print(list)
print(min(list))