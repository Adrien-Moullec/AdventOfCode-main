import os
import re
from enum import Enum

dir_path = os.path.dirname(os.path.realpath(__file__))
grid:list[list[bool]] = [[False for m in range(1000)] for n in range(1000)]

def ReadFile() -> list[str]:    
    with open (str(dir_path)+"/Input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

class LightTransition(Enum):
    TURNON = 1,
    TURNOFF = 2,
    TOGGLE = 3

class Vec2:
    x:int
    y:int
    def __init__(self, x:int, y:int) -> None:
        self.x = x
        self.y = y
    def __str__(self):
        return "{"+str(self.x)+", "+str(self.y)+"}"

class Instruction:
    point1:Vec2
    point2:Vec2
    LightGoal:LightTransition
    def __init__(self, vec1:Vec2, vec2:Vec2, LightGoal:LightTransition) -> None:
        self.point1 = vec1
        self.point2 = vec2
        self.LightGoal = LightGoal
        pass
    def __str__(self):
        return str(self.LightGoal)+":"+str(self.point1)+" - "+str(self.point2)

def GetLightEnum(inp:str) -> LightTransition:
    if inp == "turn on": return LightTransition.TURNON
    if inp == "turn off": return LightTransition.TURNOFF
    if inp == "toggle": return LightTransition.TOGGLE
    excs = [OSError('error 1'), SystemError('error 2')]
    raise ExceptionGroup('there were problems', excs) 

def GetNumber(inp:str):
    return int(inp.replace(',', ''))
    
def MatchInstruction(inp:str) -> Instruction|None:
    match = re.match(r"(toggle|turn on|turn off) (.*),(.*) through (.*),(.*)",inp)
    if (match):
        return Instruction(
            Vec2(int(match.group(3)),int(match.group(3))), 
            Vec2(int(match.group(4)),int(match.group(5))), 
            GetLightEnum(str(match.group(1)))
        )
    print("AAAAAAAA")

def CarryOutInstruction(instruct:Instruction):
    global grid

    for n in range(instruct.point1.x, instruct.po) !!!!!!!

    match instruct.LightGoal:
        case LightTransition.TURNON:
            
        case LightTransition.TURNOFF: pass
        case LightTransition.TOGGLE: pass
    
if __name__ == "__main__":
    instructions:list[Instruction] = [m for n in ReadFile() if (m := MatchInstruction(n)) is not None]
    for n in instructions:
        CarryOutInstruction(n)



### https://www.programiz.com/python-programming/regex

# [] - Group of characters I want to match ([abc] -> a=1, ac=2, hja=1)
# . - Any character (except \n) (.. -> a=0, ac=1, acd=1,acde=2)
# ^ - Starts with a character? (^a or ^ab or ^badger)
# $ - End version of ^ (a$)
# * - 0 or more occurences (ma*n -> mn/man/maaan/woman=1, main=0)
# + - * but needs at least one occurance
# ? - */+ but only 0 or 1 occurance
# {} - {n,m} at least n and at most m repititions. (a{2,3} -> abcdaat=1, aabcdaaat=2) ([0-9]{2,4} -> ab123csde=1, 12 and 345673=4 bc cap at 4)
# () - subpattern ((a|b|c)xz -> abxz=1)
# \ - Place in front of a character to remove RegEx meaning (\| -> | is now just character |)
# | - or


# Example - See if starts with The and ends in Spain

#txt = "The rain in Spain"
#x = re.search("^The.*Spain$", txt)


# Walrus Operator

# if (n := len(a)) > 10:
#     print(f"List is too long ({n} elements, expected <= 10)")

# instructions:list[Instruction] = [m for n in ReadFile() if (m := MatchInstruction(n)) is not None] ------------ MatchInstruction(x) returns Instruction|None