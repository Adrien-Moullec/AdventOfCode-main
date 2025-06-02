import os


textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
Crossword = []
crossX=0
crossY=0
directions=[
    [1,0],
    [-1,0],
    [1,1],
    [-1,1],
    [1,-1],
    [-1,-1],
    [0,1],
    [0,-1],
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
    print(str(crossY)+str(crossX))
    totalXmas = 0
    for y in range(crossY):
        for x in range(crossX):
            if (Crossword[x][y]=="X"):
                print("-------------------CHECK X: "+str(x)+","+str(y)+"--------------")
                totalXmas += CheckAllDirections([x,y])
    print("TOTAL: "+str(totalXmas))
                
def CheckAllDirections(start=[int,int]):
    xmas = 0
    for dir in directions:
        print("Check dir - "+str(dir[0])+","+str(dir[1]))

        if (IsDirectionXmas(start,dir)):
            xmas+=1
    return xmas

def IsDirectionXmas(start=[int,int], dir=[int,int]):
    print(str(start[0]))
    if (CheckListBounds(start,[crossX-1,crossY-1] ,[dir[0]*3,dir[1]*3])):        
        print("OUTOFBOUNDS")
        return False    
    print("INBOUNDS")

    isM=Crossword[start[0]+dir[0]][start[1]+dir[1]]
    isA=Crossword[start[0]+(dir[0]*2)][start[1]+(dir[1]*2)]
    isS=Crossword[start[0]+(dir[0]*3)][start[1]+(dir[1]*3)]
    if (isM=='M' and isA=="A" and isS=="S"):        
        print("IS XMAS")
        return True
    else:
        print("NotXmas")
        return False


def CheckListBounds(id=[int,int], bounds=[int,int],dir=[int,int]):
    print(id[0]+dir[0])
    print(id[1]+dir[1])
    if (id[0]+dir[0]<=bounds[0] and id[0]+dir[0]>=0 and id[1]+dir[1]<=bounds[1] and id[1]+dir[1]>=0):
        return False
    else:
        return True

if __name__ == "__main__":
    Main()