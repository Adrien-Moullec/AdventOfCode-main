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

    for plot in plots:
        count+=1
        value += GetArea(plot) * GetPerimeter(plot)
        print("Plot "+str(plantDic[plot[0]])+", "+str(count))
    
    print(value)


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

def GetPerimeter(plot=[]):
    global plantDic

    perimeter=0

    for coord in plot:
        for d in directions:
            try:
                if not plot.__contains__(coord+d):
                    perimeter+=1
            except:
                perimeter+=1
    return perimeter

def GetArea(plot=[]):
    return len(plot)
    
if __name__ == "__main__":
    Main()
