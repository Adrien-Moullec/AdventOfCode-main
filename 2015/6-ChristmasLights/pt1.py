import os
import re
from enum import Enum
from collections.abc import Callable
from types import FunctionType
from tqdm import tqdm

dir_path = os.path.dirname(os.path.realpath(__file__))
grid:list[list[bool]] = [[False for m in range(1000)] for n in range(1000)]

def ReadFile() -> list[str]:    
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]

#def WriteFile(grid:list[list[bool]]):
#    with open (str(dir_path)+"/output.txt",'r') as f:
#        for n in 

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
        if (self.point2.x < self.point1.x | self.point2.y < self.point1.y):
            print("AAAAAAAAAAAAAA")
        pass

    def __str__(self):
        return str(self.LightGoal)+":"+str(self.point1)+" - "+str(self.point2)

def GetLightEnum(inp:str) -> LightTransition:
    if inp == "turn on": return LightTransition.TURNON
    if inp == "turn off": return LightTransition.TURNOFF
    if inp == "toggle": return LightTransition.TOGGLE
    excs = [OSError('error 1'), SystemError('error 2')]
    raise ExceptionGroup('there were problems', excs) 

def MatchInstruction(inp:str) -> Instruction|None:
    match = re.match(r"(toggle|turn on|turn off) (.*),(.*) through (.*),(.*)",inp)
    if (match):
        return Instruction(
            Vec2(int(match.group(2)),int(match.group(3))), 
            Vec2(int(match.group(4)),int(match.group(5))), 
            GetLightEnum(str(match.group(1)))
        )
    print("ERROR - NONE")

def LoopPoints(instruct:Instruction, command:Callable[[int, int], None]):
    global grid

    for x in range(instruct.point1.x, instruct.point2.x + 1):
        for y in range(instruct.point1.y, instruct.point2.y + 1):
            command(x,y)

def TurnOn(x:int, y:int):
    global grid
    grid[x][y] = True
    #print("Turned "+str(Vec2(x,y))+" On.")

def TurnOff(x:int, y:int):
    global grid
    grid[x][y] = False
    #print("Turned "+str(Vec2(x,y))+" Off.")

def Toggle(x:int, y:int):
    global grid
    grid[x][y] = not grid[x][y]
    #print("Toggled "+str(Vec2(x,y))+" "+(str("On") if grid[x][y] else str("Off"))+".")

def GetFunction(I:LightTransition) -> Callable[[int, int], None]:
    match I:
        case LightTransition.TURNON: return TurnOn
        case LightTransition.TURNOFF: return TurnOff
        case LightTransition.TOGGLE: return Toggle

def CarryOut():
    global grid

    instructions:list[Instruction] = [m for n in ReadFile() if (m := MatchInstruction(n)) is not None]
    for n in tqdm(instructions, "Carrying out instructions"):
        LoopPoints(n, GetFunction(n.LightGoal))
    sumOfLights:int = sum([1 for line in grid for n in line if n])
    print(sumOfLights)

if __name__ == "__main__":
    CarryOut()
    
            
        #turnedOnLights = sum([1 for x in line if x==1])
    #print(turnedOnLights)


#568658 Too low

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