import os 
dir_path = os.path.dirname(os.path.realpath(__file__))


def ParanthesisLoader() -> str:
    with open (str(dir_path)+"/Parenthesis.txt",'r') as text:
        return "".join([line for line in text])

    print(floorNum)

def GetFloorNumber(line:str) -> int:
    floorNum=0
    for n in line:
        if (n=="("): #Go Up
            floorNum+=1
        elif (n==")"):
            floorNum-=1
    return floorNum


if __name__ == "__main__": # 138
    val = GetFloorNumber(ParanthesisLoader())
    print(val)