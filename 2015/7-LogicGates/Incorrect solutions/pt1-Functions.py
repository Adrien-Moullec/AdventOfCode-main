import os
import re
from functools import partial
from tqdm import tqdm

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> list[str]:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]   

Wires:dict[str,int] = {}

def WireString(wire:str, showBit:bool = False) -> str:
    global Wires
    if wire.isnumeric():
        return wire
    else:
        return wire +"["+ str(Wires[wire])+(" - "+(bin(Wires[wire])[2:]) if showBit else "")+"]"

def CheckWireValue(x:str) -> int:
    global Wires
    if x.isnumeric():
        return int(x)
    else:
        return int(Wires[x])

def SetDictionary(x:str):    
    global Wires
    if not x.isnumeric():
        Wires[x] = 0

def Signal(val:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(val)
    print(str(val)+" -> "+WireString(targ))

def And(w1:str, w2:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(w1) & CheckWireValue(w2)
    print(WireString(w1, True)+" & "+WireString(w2, True)+" -> "+WireString(targ, True))

def Or(w1:str, w2:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(w1) | CheckWireValue(w2)
    print(WireString(w1, True)+" | "+WireString(w2, True)+" -> "+WireString(targ, True))

def LeftShift(wire:str, amount:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(wire) << CheckWireValue(amount)
    print(WireString(wire)+" << "+str(amount)+" -> "+WireString(targ))

def RightShift(wire:str, amount:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(wire) >> CheckWireValue(amount)
    print(WireString(wire)+" >> "+str(amount)+" -> "+WireString(targ))

def Complement(wire:str, targ:str):
    global Wires
    Wires[targ] = CheckWireValue(wire)^ 65535
    print("NOT "+WireString(wire)+" -> "+WireString(targ))

def Error():
    print("ERRORRR")

Functions = {
    "AND":And,
    "OR":Or,
    "LSHIFT":LeftShift,
    "RSHIFT":RightShift
}
def MatchInstruction(inp:str) -> partial:
    global Wires
    targetWire:str

    if endMatch := re.search(r"-> (\w+)", inp): # Target Wire        
        Wires[targetWire := endMatch.group(1)] = 0
    else: 
        targetWire=""
        print("ERRRRROORRRRRR")

    if match := re.match(r"(\w+) (AND|OR|LSHIFT|RSHIFT) (\w+)",inp): # And Or Values
        SetDictionary(w1 := str(match.group(1)))
        SetDictionary(w2 := str(match.group(3)))
        return partial(
            Functions[str(match.group(2))],
            w1,
            w2,
            targetWire
        )
    elif match := re.match(r"NOT (\w+) ->",inp): # Complement
        SetDictionary(wire := str(match.group(1)))
        return partial(
            Complement,
            wire,
            targetWire
        )
    elif match := re.match(r"(\w+) ->",inp): # Signal
        SetDictionary(wire := str(match.group(1)))
        return partial(
            Signal,
            wire,
            targetWire
        )

    return partial(Error)

def Main(): #!!!!!! There is Number in AND! :O
    global Wires
    s = ReadFile()
    Orders:list[partial] = [MatchInstruction(n) for n in tqdm(s,"READ ORDERS")]
    for I in range(len(Orders)):
        Orders[I]()
        print(s[I])
    print(Wires)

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