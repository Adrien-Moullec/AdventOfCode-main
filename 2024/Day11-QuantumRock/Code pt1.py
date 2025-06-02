import os

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

rockNums = {}
tempDict = {}

def Main():
    global rockNums
    ExtractInfo()    
    #SplitRocks(GetIntInput("Enter Integers \n"))
    SplitRocks(75)

def ExtractInfo():
    global rockNums

    string = ""
    for n in textOpen[0]:
        if n.isnumeric():
            string+=str(n)
        else:
            if not rockNums.__contains__(int(string)):
                rockNums.update({int(string):1})
            else:
                rockNums[int(string)] += 1
            string=""
    if not rockNums.__contains__(int(string)):
        rockNums.update({int(string):1})
    else:
        rockNums[int(string)] += 1
    
def GetIntInput(text=str):
    try:
        return int(input(text))
    except:
        return GetIntInput("Enter VALID integer\n")

def SplitRocks(totalLoops=int):
    global rockNums
    global tempDict

    count = int
    length = int

    split1 = int
    split2 = int
    
    tempDict = {}

    for loop in range(totalLoops):
        print("---------------LOOP NO."+str(loop)+"--------------")
        tempDict = {}
        for item in rockNums: # item = rock number, rockNums[item] = count
            length = len(str(item))
            count=rockNums[item]
            if item == 0:
                RepeatCheck(1,count)
            elif length%2 == 0:
                split1 = int(str(item)[:int(length*0.5)])
                split2 = int(str(item)[int(length*0.5):])
                RepeatCheck(split1,count)
                RepeatCheck(split2,count)
            else:
                num2024 = item*2024
                RepeatCheck(num2024,count)
        rockNums.clear()

        for n in tempDict:
            rockNums.update({n:tempDict[n]})    
    
    count = 0
    for n in rockNums:
        count += rockNums[n]
    print(count)

def RepeatCheck(item=int,count=int):
    global tempDict

    if not tempDict.__contains__(item):
        tempDict.update({item:count})
    else:
        tempDict[item] += count
    

if __name__ == "__main__":
    Main()
