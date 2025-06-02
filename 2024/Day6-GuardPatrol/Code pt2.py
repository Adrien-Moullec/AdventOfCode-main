import os
from Vector2 import Vec2
import copy

ValuesOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

vanillaRoom = []
guardPath = []

bounds = Vec2()
directions = [
    Vec2(0,-1),
    Vec2(1,0),
    Vec2(0,1),
    Vec2(-1,0),
]
visitedPoints=[]
guardStartPos = Vec2()
#obstacles = []

def Main():
    ExtractInfo()
    CheckEachPoint()
    #MoveGuard()

def ExtractInfo():
    global guardStartPos  

    bounds.x = len(ValuesOpen[0])-2
    bounds.y = len(ValuesOpen)-1
    
    for y in range(len(ValuesOpen)):
        vanillaRoom.append([])
        if (ValuesOpen[y][-1:]=="\n"):
            for x in range(len(ValuesOpen[y][:-1])):
                vanillaRoom[y].append(ValuesOpen[y][:-1][x])
                if ValuesOpen[y][x]=="^":
                    guardStartPos = Vec2(x,y)

        else:
            for n in ValuesOpen[y]:
                vanillaRoom[y].append(n)
    
    guardPath = []
    for y in range(bounds.y+1):
        guardPath.append([])
        for x in range(bounds.x+1):
            if visitedPoints.__contains__(Vec2(x,y)):
                guardPath+="X"
            else:
                guardPath+=vanillaRoom[y][x]
    print(guardPath)
    print(len(visitedPoints))


def CheckEachPoint():
    counter = 0
    for y in range(len(guardPath)):
        print("Line Number "+str(y))
        for x in range(len(guardPath)):
            #print("---------------Course ID - "+str(Vec2(x,y))+"------------")
            newCourse = copy.deepcopy(guardPath)
            if guardPath[y][x] == "X":
                newCourse[y][x] = "#"
                if IsCourseALoop(Vec2(x,y)):
                    counter+=1
                
    print(counter)

def GetGuardCourse(): 
    global guardPos
    global visitedPoints
    dirID=0

    checkPos = Vec2()

    while (guardPos.x > 0 and guardPos.x < bounds.x and guardPos.y > 0 and guardPos.y < bounds.y):
            
        checkPos = guardPos+directions[dirID]

        if guardPath[checkPos.y][checkPos.x]=="#":
            ChangeDirection()
        else:
            guardPos=checkPos
            print("NEW POS = "+str(guardPos))
            if not visitedPoints.__contains__(guardPos):
                visitedPoints.append(guardPos)
    return visitedPoints

def IsCourseALoop(newObstacle = Vec2):
    global guardStartPos
    #global obstacles

    dirID = 0

    allObstacleEncounters = [] #Direction, obstacle pos
    guardPos = guardStartPos
    checkPos = Vec2()

    while (guardPos.x > 0 and guardPos.x < bounds.x and guardPos.y > 0 and guardPos.y < bounds.y):
            
        checkPos = guardPos+directions[dirID]

        if guardPath[checkPos.y][checkPos.x]=="#" or checkPos==newObstacle:
            if allObstacleEncounters.__contains__([directions[dirID],checkPos]):
                #print("Course is loop")
                return True
            
            allObstacleEncounters.append([directions[dirID],checkPos])
            dirID = ChangeDirection(dirID)
        else:
            #print("NEW POS = "+str(checkPos))
            guardPos=checkPos
    #print("Course isn't loop")
    return False

def ChangeDirection(ID):
    
    ID+=1
    if ID>3:
        ID=0
    return ID

if __name__ == "__main__":
    Main()

#not 4972


#Try