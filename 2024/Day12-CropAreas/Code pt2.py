import os
import copy
from Vector2 import Vec2

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

directions = [
    Vec2(0,1),
    Vec2(1,0),
    Vec2(0,-1),
    Vec2(-1,0),
]
plantDic = {}
plots=[]

def Main():
    ExtractInfo()
    GetPlots()
    print(plots)

    value = 0
    for plot in range(len(plots)):
        print("Plot values: "+str(plot)+"/"+str(len(plots)))
        value += GetPerimeters(plots[plot]) * len(plots[plot])
    print(value)

def ExtractInfo():
    global plantDic

    for y in range(len(textOpen)):
        for x in range(len(textOpen[y])):
            if textOpen[y][x] != "\n":
                plantDic.update({Vec2(x,y):textOpen[y][x]})

def GetPlots():
    global plots
    global plantDic

    counter = 0

    for y in range(len(textOpen)):
        print(str(y)+"/"+str(len(textOpen)))
        for x in range(len(textOpen[0])-1):
            hasCoords = False
            for n in plots:
                if n.__contains__(Vec2(x,y)):
                    hasCoords = True
            if not hasCoords:
                counter+=1
                FindWholePlot(Vec2(x,y), plantDic[Vec2(x,y)])
    
    value = 0
    count=0

def FindWholePlot(start = Vec2, checkPlotChar = str):
    global plantDic
    global directions
    global plots

    newPlot = [copy.deepcopy(start)]
    temp = []
    checkPlants = [copy.deepcopy(start)]
    hasFoundNew = False

    while True:
        temp=[]
        hasFoundNew = False
        for coords in checkPlants:
            for d in directions:
                try:
                    if plantDic[coords+d] == checkPlotChar and not newPlot.__contains__(coords+d) and not temp.__contains__(coords+d):
                        hasFoundNew = True
                        temp.append(copy.deepcopy(coords+d))
                except:
                    pass
        checkPlants = []
        for i in temp:
            newPlot.append(copy.deepcopy(i))
            checkPlants.append(copy.deepcopy(i))
        
        if not hasFoundNew:
            break
        
    
    plots.append(copy.deepcopy(newPlot))

def GetPerimeters(plot=[]):
    global plantDic

    perimeters = 0
    sides=[]
    checkedLines=[]

    for coord in plot:
        for d in directions:
            if not plot.__contains__(coord+d):
                sides.append([[coord,coord+d]])    
    
    temp=[]
    doBreak = False

    while True:
        doBreak = False

        for check1 in range(len(sides)-1):
            for check2 in range(check1+1,len(sides)):
                for n in range(len(sides[check1])):
                    for m in range(len(sides[check2])):
                        for d in directions:
                            if sides[check1][n][0]+d==sides[check2][m][0] and sides[check1][n][1]+d==sides[check2][m][1]:
                                temp = sides[check2][m]
                                sides[check2].remove(sides[check2][m])
                                sides[check1].append(temp)
                                doBreak = True
                            if doBreak:
                                break
                        if doBreak:
                            break
                    if doBreak:
                        break
                if doBreak:
                    break
            if doBreak:
                break
        if not doBreak:
            print("DIDN'T FIND ALTERNATIVE THING")
            break
    
    value = 0
    for n in sides:
        if len(n)>0:
            value+=1
    
    return value
    
if __name__ == "__main__":
    Main()
