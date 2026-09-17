import os 
dir_path = os.path.dirname(os.path.realpath(__file__))
def ReadFile() -> list[str]:    
    with open (str(dir_path)+"/Input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

naughtySubstrings:list[str] = [
    "ab",
    "cd",
    "pq",
    "xy"
]
vowels:list[str] = [
    "a", "e", "i", "o", "u"
]

def NiceCheck(input:str) -> bool:
    global vowels
    for naughtyText in naughtySubstrings:
        if naughtyText in input:
            print(input+" - "+naughtyText+" in string!")
            return False
        
    old:str = ''
    duplicate:bool = False
    foundVowels:str = ''

    for n in input:
        if vowels.__contains__(str(n)):
            foundVowels+=str(n)
        if n==old:
            duplicate = True
        old = n
        
    return duplicate and len(foundVowels) >= 3
        
                
def GetNiceCount(stringList:list[str]) -> int:
    return sum([1 for string in stringList if NiceCheck(string)])


if __name__ == "__main__":
    text:list[str] = ReadFile()
    #print(NiceCheck("egddgupjkqwfiwsjl"))
    print(GetNiceCount(text))