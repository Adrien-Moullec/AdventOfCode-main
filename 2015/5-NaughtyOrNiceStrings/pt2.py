import os 
dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> list[str]:    
    with open (str(dir_path)+"/Input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

def NiceCheck2(inputStr:str) -> bool:
        
    old:str = ''
    older:str = ''

    RepeatingSandwichLetter:bool = False
    RepeatingPair:bool = False
    repeatingPairs:list[str] = []
    repeatingSandwiches:list[str] = []

    for n in inputStr:

        if n == older:
            RepeatingSandwichLetter = True
            repeatingSandwiches.append(n+old+older)
        if old != '':
            if inputStr.count(old+n) >= 2:
                RepeatingPair = True
                repeatingPairs.append(old+n)

        older = old
        old = n

    #if (RepeatingSandwichLetter and RepeatingPair):
    print(inputStr+" - Pairs: "+str(repeatingPairs)+", Cluster: "+str(repeatingSandwiches))

    return RepeatingSandwichLetter and RepeatingPair       
                
def GetNiceCount(stringList:list[str]) -> int:
    return sum([1 for string in stringList if NiceCheck2(string)])


if __name__ == "__main__":
    text:list[str] = ReadFile()
    print(GetNiceCount(text))