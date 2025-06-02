import os
from Vector2 import Vec2

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

f = open(os.path.dirname(os.path.realpath(__file__))+'/Output.txt','w')


bounds = Vec2()

directions = [
    Vec2(0,-1),
    Vec2(1,0),
    Vec2(0,1),
    Vec2(-1,0),
]
dirID = 0

guardPos = Vec2()
guardStartPos = Vec2()
obstacles = []
visitedPoints = []

def Main():
    ExtractInfo()
    MoveGuard()
    OutputText()

def ExtractInfo():
    global guardPos
    global guardStartPos
    global obstacles
    global visitedPoints

    bounds.x = len(textOpen[0])-2
    bounds.y = len(textOpen)-1
    for y in range(len(textOpen)):
        for x in range(len(textOpen[y])):
            if textOpen[y][x] == "^":
                guardPos = Vec2(x,y)
                guardStartPos = Vec2(x,y)
                visitedPoints.append(guardPos)
            elif textOpen[y][x] == "#":
                obstacles.append(Vec2(x,y))

def MoveGuard():
    global guardPos
    global dirID
    global obstacles
    global visitedPoints

    checkPos = Vec2()

    while (guardPos.x > 0 and guardPos.x < bounds.x and guardPos.y > 0 and guardPos.y < bounds.y):
            
        checkPos = guardPos+directions[dirID]

        if obstacles.__contains__(checkPos):
            ChangeDirection()
        else:
            guardPos=checkPos
            print("NEW POS = "+str(guardPos))
            if not visitedPoints.__contains__(guardPos):
                visitedPoints.append(guardPos)

def OutputText():
    global guardStartPos
    global guardPos
    global obstacles
    global visitedPoints

    textSend = ""
    for y in range(bounds.y+1):
        if textSend!="":
            textSend += "\n"
        for x in range(bounds.x+1):
            if guardStartPos == Vec2(x,y):
                textSend+="&"
            elif obstacles.__contains__(Vec2(x,y)):
                textSend+="#"
            elif visitedPoints.__contains__(Vec2(x,y)):
                textSend+="X"
            else:
                textSend+="."
    print(textSend)
    f.write(
        textSend
    )    
    print(len(visitedPoints))

def ChangeDirection():
    global dirID
    dirID+=1
    if dirID>3:
        dirID=0

if __name__ == "__main__":
    Main()

#not 4972


#Try