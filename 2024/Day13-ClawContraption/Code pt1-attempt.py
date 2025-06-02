import os
import copy
from Vector2 import Vec2

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
ClawMachines=[]

def Main(): #A = 3 tokens, B = 1 token
    ExtractInfo()
    #FindCheapestSolution()

def ExtractInfo():
    global ClawMachines
    data = []
    counter = -1

    for line in textOpen:
        multstring=""
        counter+=1
        xC = -1
        yC = -1
        if counter!=3:
            for n in line:
                if n.isnumeric():
                    multstring+=n
                elif multstring!="":
                    if xC==-1:
                        xC = int(multstring)
                        multstring=""
            yC = int(multstring)
            data.append(Vec2(xC,yC))
        else:
            ClawMachines.append(copy.deepcopy(data))
            data = []
            counter=-1
    
    ClawMachines.append(copy.deepcopy(data))    
    print(ClawMachines)

def FindCheapestSolution():
    global ClawMachines
    cheapestCost = int

    allSols = []

    for clawMach in ClawMachines:
        cheapestCost = -1
        print("------------------"+str(clawMach)+"----------------")
        counter = 0
        cheapestA = -1
        cheapestB = -1
        while not counter*clawMach[0].x > clawMach[2].x and not counter*clawMach[0].y > clawMach[2].y:
            counter+=1
            cost = int
            if (clawMach[2]-(clawMach[0]*counter))%clawMach[1]==Vec2(0,0):
                ACountToken = (counter*3)
                BCountToken = int(((clawMach[2]-(clawMach[0]*counter))/clawMach[1]).x)
                cost = ACountToken + BCountToken
                print("SOL!Value = "+str(cost))
                if (cost < cheapestCost or cheapestCost==-1) and cheapestB <= 100:
                    cheapestA = counter+0
                    cheapestB = BCountToken+0
                    cheapestCost = copy.deepcopy(cost)
            if counter>100:
                break
        
        if cheapestA <= 100 and cheapestB <= 100 and not cheapestA==-1 and not cheapestB==-1:
            test = Vec2(cheapestA*clawMach[0].x + cheapestB*clawMach[1].x,   cheapestA*clawMach[0].y + cheapestB*clawMach[1].y)
            print(str(cheapestCost)+","+str(Vec2(cheapestA,cheapestB))+", "+str(test))
            if test==clawMach[2]:
                allSols.append(Vec2(cheapestA,cheapestB))
    
    totalCost = 0
    for n in allSols:
        if n!=Vec2(-1,-1) and n.x<=100 and n.y<=100:
            totalCost += (n.x*3) + n.y
    print(totalCost)

    
if __name__ == "__main__":
    Main()
