import os
import itertools

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
charDict = {}
yBound = len(textOpen)
xBound = len(textOpen[0])-1
uniqueNodePlaces = []

def Main():
    global uniqueNodePlaces
   
    ExtractInfo()
    LoopNodePoints()    
   
    print("Length of node list = "+str(len(uniqueNodePlaces)))

def ExtractInfo():
    global textOpen
   
    for y in range(len(textOpen)):
        for x in range(len(textOpen[y])):
            char = textOpen[y][x]
            if char!="." and char!="\n":
                if char not in charDict:
                    charDict.update({char : [[x,y]]})
                else:
                    temp = ((charDict[char]))
                    temp.append([x,y])
                    charDict[char]=temp

def LoopNodePoints():
    for n in charDict:
        coordList = charDict[n]
        print("------------"+str(n)+"------------")
        for coords in itertools.product(coordList, repeat=2):
            FindAntinodePoint(coords[0],coords[1])

def FindAntinodePoint(point1=[int,int],point2=[int,int]):
   
    x=point2[0]-point1[0]
    y=point2[1]-point1[1]    
    if x==0 and y==0:
        return
       
    point = [point2[0]+x,point2[1]+y]
    #print(str(point1)+" and "+str(point2)+": "+ str(point))
   
    if IsPointValid(point):
        AddToUniqueNodeList(point)
               
def AddToUniqueNodeList(p=[int,int]):
    global uniqueNodePlaces
   
    if not uniqueNodePlaces.__contains__(p):
        uniqueNodePlaces.append(p)
        #print("Added point")
    #else:
        #print("Already Contains Point")

def IsPointValid(p=[int,int]):
    global xBound
    global yBound
   
    if p[0] >= 0 and p[0] < xBound and p[1] >= 0 and p[1] < yBound:
        return True
    #print("Not within Bounds")
    return False

if __name__ == "__main__":
    Main()
