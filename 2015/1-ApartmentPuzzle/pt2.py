import copy
import os 
dir_path = os.path.dirname(os.path.realpath(__file__))



def ParanthesisChecker():
    floorNum=0
    characterPosition=0
    foundPosition=-1
    with open (str(dir_path)+"/Parenthesis.txt",'r') as text:
        for line in text:
            for n in line:
                characterPosition+=1
                if (n=="("): #Go Up
                    floorNum+=1
                elif (n==")"):
                    floorNum-=1
                print("CurrentFloor = "+str(floorNum)+", foundPos = "+str(foundPosition)+", characterPos = "+str(characterPosition))
                if (floorNum == -1 and foundPosition == -1):
                    print("NOW")
                    foundPosition= copy.deepcopy(characterPosition)
    print(foundPosition)

if __name__ == "__main__":
    ParanthesisChecker()