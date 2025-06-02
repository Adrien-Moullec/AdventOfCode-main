import os
import itertools

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
Calibrations = []
totalCalScore = 0
counter=-1

def Main():
    GetCalibrations()
    CheckCalibrations()

def GetCalibrations():
    global Calibrations
    for line in textOpen:
        stringOutput=""
        getArray=[]
        for n in line:
            if n.isnumeric():
                stringOutput+=n
            elif (n==":" or n==" ") and stringOutput!="":
                getArray.append(int(stringOutput))
                stringOutput=""
        if stringOutput!="":
            getArray.append(int(stringOutput))
        Calibrations.append(getArray)
       
def CheckCalibrations():
    global Calibrations
    global totalCalScore
    counter = -1
    for cal in Calibrations:
        counter+=1
        if CheckEachOperation(cal):
            print("Loop: "+str(counter)+" = "+str(True))

            totalCalScore+=cal[0]
        else:
            print("Loop: "+str(counter)+" = "+str(False))
    print(totalCalScore)
       
def CheckEachOperation(items=[int]):
    for opList in itertools.product([0, 1, 2], repeat=len(items[1:])-1):
        checkNum=items[1]
        for op in range(len(opList)):
            if opList[op]==0:
                checkNum += items[op+2]
            elif opList[op]==1:                
                checkNum *= items[op+2]
            elif opList[op]==2:
                checkNum=int(str(checkNum)+str(items[op+2]))
        if checkNum == items[0]:
            return True
    return False            

if __name__=="__main__":
    Main()
