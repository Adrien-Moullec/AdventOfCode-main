import os
import numpy as np

grid=[]
xLength=0
yLength=0

machineSum=0

text = open(os.path.dirname(os.path.realpath(__file__))+'/MachineCode.txt','r')


def CheckSurrounding(x=int,y=int):
    print(str(x)+","+str(y))
    surroundingVector=[]
    foundVectors=[]
    numbers=[]
    numberSingle=''
    isValid=False
    xmin = np.clip(x-1,0,int(xLength)-1)
    xmax = np.clip(x+1,0,int(xLength)-1)
    ymin = np.clip(y-1,0,int(yLength)-1)
    ymax = np.clip(y+1,0,int(yLength)-1)
    for j in range(int(ymin),int(ymax)+1):
        for i in range(int(xmin),int(xmax)+1):
            #print("X="+str(j)+", Y="+str(i))
            #print(str(grid[j][i]))
            if (grid[j][i].isnumeric()):
                surroundingVector.append([j,i])
                isValid=True
                #print('Found surrounding number')
    for o in surroundingVector:
        #Find first number working backwards
        temp=(str(o[0])+","+str(o[1]))
        if (not foundVectors.__contains__(temp)):
            numberSingle=''
            count=0
            foundVectors.append(o)
            while (True):
                count-=1
                if (o[1]+count>=0):
                    if (not (grid[o[0]][o[1]+count]).isnumeric()):
                        count+=1
                        break
                else:
                    count+=1
                    break
            while (True):
                if (grid[o[0]][o[1]+count].isnumeric()):
                    numberSingle=numberSingle+str(grid[o[0]][o[1]+count])
                    foundVectors.append(str(o[0])+","+str(o[1]+count))
                else:
                    break           
                count+=1
            numbers.append(int(numberSingle))
    if (len(numbers)==2):
        print(str(numbers))
        return (numbers[0]*numbers[1])
    else:
        return 0
            
        
    

    
countX=-1
countY=-1
gearLocations=[]

for line in text:
    grid.append(line)
    countY+=1
    countX=-1
    for n in line:
        countX+=1
        if (n=='*'):
            gearLocations.append([countX,countY])
xLength=140
yLength=140
for n in range(0,len(grid)):
    grid[n].replace('\n','')
#print(gearLocations)
totalSum=0
for p in gearLocations:
    totalSum += CheckSurrounding(p[0],p[1])
print(totalSum)