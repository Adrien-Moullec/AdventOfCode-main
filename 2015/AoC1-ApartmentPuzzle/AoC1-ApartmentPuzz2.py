import copy

floorNum=0
characterPosition=0
foundPosition=-1

with open ('C:\Current Projects\AdventOfCode/2015\AoC2-ApartmentPuzz2\Parenthesis.txt','r') as text:
    for line in text:
        for n in line:
            characterPosition+=1
            if (n=="("): #Go Up
                floorNum+=1
            elif (n==")"):
                floorNum-=1
            print("CurrentFloor = "+str(floorNum)+", foundPos = "+str(foundPosition)+", characterPos = "+str(characterPosition))
            if (floorNum == -1 and foundPosition == -1):
                print("NOW")
                foundPosition= copy.deepcopy(characterPosition)

print(foundPosition)