import os
import re
from functools import partial
from tqdm import tqdm

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> list[str]:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

def GetCharacterReduction(input:str) -> int:
    reduction:int = 2
    if (values := re.findall(r"(\\x[a-f0-9][a-f[0-9]|\\\\|\\\")",input)):
        reduction += sum([len(n)-1 for n in values])
    print(reduction)
        
    return reduction

def Main(): # 1131 too low
    strings:list[str] = [n.replace('\n', '') for n in ReadFile()]
    test = [GetCharacterReduction(n) for n in strings]
    print(sum([n for n in test]))

if __name__ == "__main__":
    Main()