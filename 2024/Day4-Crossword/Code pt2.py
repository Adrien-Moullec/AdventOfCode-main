import os

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
Crossword = []
crossX=0
crossY=0
directionCross=[
    [1,1],
    [-1,-1],
    [1,-1],
    [-1,1],
]

def Main():
    clear = lambda: os.system('cls')
    clear()
    GetCrossword()
    CheckCrossword()

def GetCrossword():
    global crossX
    global crossY

    for line in textOpen:
        if line[-1:]=="\n":
            Crossword.append(line[:-1])
        else:
            Crossword.append(line)
    crossY=len(Crossword)
    crossX=len(Crossword[0])

def CheckCrossword():
    totalXmas = 0
    for y in range(crossY):
        for x in range(crossX):
            if (Crossword[y][x]=="A"):
                print("-------------------CHECK A: "+str(x)+","+str(y)+"--------------")
                totalXmas += CheckAllDirections([y,x])
    print("TOTAL: "+str(totalXmas))
                
def CheckAllDirections(start=[int,int]):
    counter=0
    xmas = 0
    for dir in directionCross:
        print("Start:"+str(start)+", Check dir - "+str(dir))
        if (IsDirectionXmas(start,dir)):
            counter+=1
    print("Counter = "+str(counter))
    if (counter==2):
        xmas+=1
        print("HAS CROSS")
    return xmas

def IsDirectionXmas(start=[int,int], dir=[int,int]):
    if (CheckListBounds(start,[crossY-1,crossX-1] ,dir)):        
        print("OUTOFBOUNDS")
        return False    
    print("INBOUNDS")
    
    isM=Crossword[start[0]+dir[0]][start[1]+dir[1]]=="M"
    isS=Crossword[start[0]-dir[0]][start[1]-dir[1]]=="S"
    if (isM and isS):        
        print("IS X-MAS")
        return True
    else:
        print("Not X-MAS")
        return False


def CheckListBounds(id=[int,int], bounds=[int,int],dir=[int,int]):
    posCheck = id[0]+dir[0]<=bounds[0] and id[0]+dir[0]>=0 and id[1]+dir[1]<=bounds[1] and id[1]+dir[1]>=0
    negCheck = id[0]-dir[0]<=bounds[0] and id[0]-dir[0]>=0 and id[1]-dir[1]<=bounds[1] and id[1]-dir[1]>=0
    if (posCheck and negCheck):
        return False
    else:
        return True

if __name__ == "__main__":
    Main()