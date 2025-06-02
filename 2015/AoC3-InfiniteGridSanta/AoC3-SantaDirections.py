
xCo=0
yCo=0
coordinateList=[str(0)+str(0)]

with open ('C:\Current Projects\AdventOfCode/2015\AoC3-InfiniteGridSanta/Directions.txt','r') as text:
    for line in text:
        for n in line:
            if (n=='^'):
                yCo+=1
            elif (n=='>'):
                xCo+=1
            elif (n=='v'):
                yCo-=1
            elif (n=='<'):
                xCo-=1
            coordinateList.append(str(xCo)+str(yCo))
    print(coordinateList)
    coordinateList=list(set(coordinateList))
    print(coordinateList)
    print(len(coordinateList))

