import os
from Vector2 import Vec2
s=str
textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
f = open(os.path.dirname(os.path.realpath(__file__))+'/Output.txt','w')
hikeCoords = {}
paths = []
directions = [
    Vec2(0,1),
    Vec2(1,0),
    Vec2(0,-1),
    Vec2(-1,0),
]
xbound=len(textOpen[0])-1
ybound=len(textOpen)

def Main():
    ExtractInfo()
    FindPath()

def ExtractInfo():
    global textOpen
    global hikeCoords

    for y in range(len(textOpen)):
        for x in range(len(textOpen[y])):
            if textOpen[y][x] != '\n' and textOpen[y][x] != ".":
                hikeCoords.update( {Vec2(x,y) : int(textOpen[y][x])} )
    #for n in hikeCoords:
    #    print(str(n)+": "+str(hikeCoords[n]))

def FindPath():
    global hikeCoords
    global paths

    #Get all Zero locations first and make the start of each list
    for n in hikeCoords:
        if hikeCoords[n]==0:
            paths.append([[n]])

    #print(paths)

    for l in range(len(paths)):      
        print("Lists = "+str(l))  
        for num in range(0,9):
            #print("Sub list = "+str(paths[l][num]))
            #print("-----------------Find "+str(num)+"--------------------")

            #print("----------LOOP "+str(paths[list]))
            nextPathPoint = []
            for coord in paths[l][num]:
                #print("coord "+str(coord))
                for item in CheckNextPoints(coord,num):
                    nextPathPoint.append(item)
            nextPathPoint=list(dict.fromkeys(nextPathPoint))
            paths[l].append(nextPathPoint)
    
    counter = 0
    for l in paths:
        thing=-1
        for item in l:
            thing+=1
            #print(str(thing)+": "+str(item))
        counter+=len(l[9])
    print(counter)
            

def CheckNextPoints(currentCoords=Vec2, currentID=int):
    global hikeCoords
    global directions

    output = []
    #print("LOOK FOR "+str(currentID+1))
    for dir in directions:
        try:
            newCoords=currentCoords+dir
            #print(str(newCoords)+" is "+ str(hikeCoords[newCoords]))
            if (hikeCoords[newCoords])==(currentID+1):
                output.append(newCoords)
        except:
            pass
            #print("out of bounds")
    
    return output


if __name__ == "__main__":
    Main()
