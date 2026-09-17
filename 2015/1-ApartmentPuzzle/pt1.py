import os 
dir_path = os.path.dirname(os.path.realpath(__file__))


def ParanthesisChecker():
    floorNum=0
    with open (str(dir_path)+"/Parenthesis.txt",'r') as text:
        for line in text:
            for n in line:
                if (n=="("): #Go Up
                    floorNum+=1
                elif (n==")"):
                    floorNum-=1

    print(floorNum)

if __name__ == "__main__":
    ParanthesisChecker()