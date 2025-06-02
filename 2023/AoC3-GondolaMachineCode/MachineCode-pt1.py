import os
import numpy as np

grid=[]
xLength=0
yLength=0

machineSum=0

text = open(os.path.dirname(os.path.realpath(__file__))+'/MachineCode.txt','r')


def CheckSurrounding(x=int,y=int,check=bool):
    print(str(x)+","+str(y))
    isValid=False
    xmin = np.clip(x-1,0,int(xLength)-1)
    xmax = np.clip(x+1,0,int(xLength)-1)
    ymin = np.clip(y-1,0,int(yLength)-1)
    ymax = np.clip(y+1,0,int(yLength)-1)
    if (not check):
        for j in range(int(ymin),int(ymax)+1):
            for i in range(int(xmin),int(xmax)+1):
                print(str(grid[j][i]))
                if (not grid[j][i].isnumeric() and grid[j][i]!='.'):
                    isValid=True
                    print('Found surrounding symbol')
    else:
        isValid=True
        print('Already Valid')
    return isValid

for line in text:
    grid.append(line)

for n in range(0,len(grid)):
    grid[n].replace('\n','')

xLength=len(grid[0])-1
yLength=len(grid)-1
print(xLength)
print(yLength)
countX=-1
countY=-1
number=''
for y in grid:
    countY+=1
    countX=-1
    validNumber=False
    number=''
    for x in y:
        countX+=1
        if (x.isnumeric()):
            print('Number = '+str(x))
            number=number+str(x)
            validNumber=CheckSurrounding(countX,countY,validNumber)
        elif (not x.isnumeric() and number!=''):
            if (validNumber):
                print('EndNumber, is valid')
                machineSum+=int(number)
                number=''
                validNumber=False
            else:
                print("EndNumber, isn't valid")
                number=''
        
        print(machineSum)   
print(machineSum)

