import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> str:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return text.readline().replace('\n','')


def GetNextIteration(input:str) -> str:
    # ord('a') = 97
    # ord('z') = 122
    
    if (match := re.search(r"[iol]", input)):
        for m in range(len(input)):
            if input[m] == "i" or input[m] == "o" or input[m] == "l":
                input = input[:m] + str(chr(ord(str(input[m])) + 1))
                for l in range(7-m):
                    input += "a"
    else:
        for n in range(len(input)-1,-1, -1):
            if ord(input[n]) == 122:
                input = input[:n] + str("a") + input[n+1:]
                continue
            else:
                input = input[:n] + str(chr(ord(str(input[n])) + 1)) + input[n+1:]
                break
    return(input)
    #if asc := ord(input[1:]) == 122:

def PairsCount(inp:str) -> int:

    PairCheckList = [list(g) for k,g in itertools.groupby(inp)]
    Checked:dict[str,int] ={}
    
    for n in PairCheckList:
        if Checked.__contains__(n[0]):
            Checked[n[0]] = max(math.trunc(len(n) / 2), Checked[n[0]])
        else:
            Checked[n[0]] = math.trunc(len(n) / 2)
    return sum([n for n in Checked.values()])

def Contains3Straight(inp:str) -> bool:
    old = ""
    older = ""

    for n in inp:
        if old != "" and older != "":            
            if ord(n) == ord(old) + 1 and ord(old) == ord(older) + 1:
                return True

        older = old
        old = n
    return False


def IsValidPassword(inp:str) -> bool:
    pairs:int = PairsCount(inp)
    straight:bool = Contains3Straight(inp)
    if not (match := re.search(r"[iol]", inp)) and pairs > 1 and straight:
        return True
    return False
        
def FindNextSolution(input:str) -> str:

    nextPassWord:str = GetNextIteration(input)

    while (True):
        if IsValidPassword(nextPassWord):
            print("Valid password")
            return nextPassWord
        nextPassWord = GetNextIteration(nextPassWord)



def Main():
    start = ReadFile()
    print(password := FindNextSolution(start))
    print(newPassword := FindNextSolution(password))

if __name__ == "__main__":
    Main()