
floorNum=0

with open ('C:\Current Projects\AdventOfCode/2015\AoC1-ApartmentPuzzle\Parenthesis.txt','r') as text:
    for line in text:
        for n in line:
            if (n=="("): #Go Up
                floorNum+=1
            elif (n==")"):
                floorNum-=1

print(floorNum)