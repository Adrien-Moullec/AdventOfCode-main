import os
import re
from functools import partial
from tqdm import tqdm
import itertools

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> str:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return text.readline().replace('\n','')

def LookSay(input:str) -> str:
    output:str = ""
    currentNum=input[:1]
    counter=0

    for c in input:
        if c == currentNum:
            counter += 1
        else:
            output += str(counter) + str(currentNum)
            currentNum = c
            counter = 1
    
    output += str(counter) + str(currentNum)
    return output

def Main():
    start = ReadFile()
    current = start
    for n in tqdm(range(int(input("Number of iterations"))),"iterations"):
        current = LookSay(current)
    print(len(current))

if __name__ == "__main__":
    Main()