import os
import itertools
import copy

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
f = open(os.path.dirname(os.path.realpath(__file__))+'/Output.txt','w')
charDict = {}
yBound = len(textOpen)
xBound = len(textOpen[0])-1
uniqueNodePlaces = []

def Main():
    global uniqueNodePlaces
   
    ExtractInfo()
    LoopNodePoints()
    OutputText()
    
    print(uniqueNodePlaces)
    print("Length of node list = "+str(len(uniqueNodePlaces)))

def ExtractInfo():
    global textOpen
   
    for y in range(len(textOpen)):
        for x in range(len(textOpen[y])):
            char = textOpen[y][x]
            if char!="." and char!="\n" and char!="#":
                if char not in charDict:
                    charDict.update({char : [[x,y]]})
                else:
                    temp = ((charDict[char]))
                    temp.append([x,y])
                    charDict[char]=temp

def LoopNodePoints():
    global uniqueNodePlaces

    for n in charDict:
        coordList = charDict[n]
        print("------------"+str(n)+"------------")
        if len(coordList)>1:
            for n in coordList:
                if not uniqueNodePlaces.__contains__(n):
                    uniqueNodePlaces.append(copy.deepcopy(n))
                    print("Added point from letter pos: "+str(n))

            for coords in itertools.product(coordList, repeat=2):
                FindPoints(coords[0],coords[1])

def FindPoints(point1=[int,int],point2=[int,int]):
   
    x=point2[0]-point1[0]
    y=point2[1]-point1[1]    
    if x==0 and y==0:
        return

    print(str(point1)+" and "+str(point2)+": vec="+ str([x,y]))
    
    AddToUniqueNodeList(point2, [x,y])
               
def AddToUniqueNodeList(start=[int,int],vec=[int,int]):
    global uniqueNodePlaces
    p=[start[0]+vec[0],start[1]+vec[1]]
    
    while True:
        if IsPointValid(p):
            if not uniqueNodePlaces.__contains__(p):
                uniqueNodePlaces.append(copy.deepcopy(p))
                print("Added point:"+str(p))
            else:
                print("Already Contains Point:"+str(p))
            p[0]+=vec[0]
            p[1]+=vec[1]
        else:
            return

def IsPointValid(p=[int,int]):
    global xBound
    global yBound
   
    if p[0] >= 0 and p[0] < xBound and p[1] >= 0 and p[1] < yBound:
        return True
    #print("Not within Bounds")
    return False

def OutputText():
    textSend=""
    for y in range(yBound):
        for x in range(xBound):
            if uniqueNodePlaces.__contains__([x,y]):
                textSend+="#"
            else:
                textSend+="."
        textSend+="\n"
    print(textSend)
    f.write(
        textSend
    )    

if __name__ == "__main__":
    Main()
