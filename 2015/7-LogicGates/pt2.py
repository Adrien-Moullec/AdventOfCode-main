import os
import re
from functools import partial
from tqdm import tqdm
from time import sleep

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> list[str]:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]   

Wires:dict[str,partial] = {}
cache:dict[str,int] = {}

def CheckWireValue(x:str) -> int:
    global cache

    if x.isnumeric():
        return int(x)
    
    value:int
    if cache.__contains__(x):
        value = cache[x]
    else:
        value = Wires[x]()
        cache[x] = value
        print(x+" = "+str(value))
    return value


def Signal(wire:str) -> int:
    #print(wire)
    return CheckWireValue(wire)

def Complement(wire:str) -> int:
    #print("Not "+wire)
    return CheckWireValue(wire)^ 65535

def And(w1:str, w2:str) -> int:
    #print(w1+" and "+w2)
    return CheckWireValue(w1) & CheckWireValue(w2)

def Or(w1:str, w2:str) -> int:
    #print(w1+" or "+w2)
    return CheckWireValue(w1) | CheckWireValue(w2)

def LeftShift(wire:str, amount:str) -> int:
    #print(wire+" << "+amount)
    return CheckWireValue(wire) << CheckWireValue(amount) & 65535

def RightShift(wire:str, amount:str) -> int:
    #print(wire+" >> "+amount)
    return CheckWireValue(wire) >> CheckWireValue(amount)

Functions = {
    "AND":And,
    "OR":Or,
    "LSHIFT":LeftShift,
    "RSHIFT":RightShift
}

def MatchInstruction(inp:str):
    global Wires
    targetWire:str

    if endMatch := re.search(r"-> (\w+)", inp): # Target Wire        
        targetWire = str(endMatch.group(1))
    else: 
        targetWire=""

    if match := re.match(r"(\w+) (AND|OR|LSHIFT|RSHIFT) (\w+)",inp): # And Or Values
        Wires[targetWire] = partial(
            Functions[str(match.group(2))],
            str(match.group(1)),
            str(match.group(3))
        )        
    elif match := re.match(r"NOT (\w+) ->",inp): # Complement
        Wires[targetWire] = partial(
            Complement,
            str(match.group(1))
        )
    elif match := re.match(r"(\w+) ->",inp): # Signal
        Wires[targetWire] = partial(
            Signal,
            str(match.group(1))
        )

def Main():
    global Wires
    global cache

    for n in ReadFile():
        MatchInstruction(n)
    temp = partial(
        Signal,
        str(Wires["a"]())
    )    
    for n in ReadFile():
        MatchInstruction(n)
    cache.clear()
    Wires["b"] = temp
    print(Wires["a"]())
    #t

if __name__ == "__main__":
    Main()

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

#& 	AND	Sets each bit to 1 if both bits are 1	x & y	
#|	OR	Sets each bit to 1 if one of two bits is 1	x | y	
#^	XOR	Sets each bit to 1 if only one of two bits is 1	x ^ y	
#~	NOT	Inverts all the bits	~x	
#<<	Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2	
#>>	Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off