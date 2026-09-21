import os
import re
from enum import Enum
from collections.abc import Callable
from types import FunctionType
from tqdm import tqdm
from abc import ABC, abstractmethod

dir_path = os.path.dirname(os.path.realpath(__file__))

def ReadFile() -> list[str]:
    with open (str(dir_path)+"/input.txt",'r') as text:
        return [line.replace('\n','') for line in text]   

Wires:dict[str,int] = {}

class Instruction(ABC):
    targetWire:str

    @abstractmethod
    def CarryInstruction(self):
        pass

    @abstractmethod
    def AddToDictionary(self):
        pass

class NumSignal(Instruction):
    value:int

    def __init__(self, targ:str, val:int) -> None:
        self.targetWire = targ
        self.value = val

    def CarryInstruction(self):
        global Wires
        Wires[self.targetWire] = self.value

    def AddToDictionary(self):
        global Wires
        Wires[self.targetWire] = 0

class BitwiseAndOr(Instruction):
    wire1:str
    wire2:str
    And:bool

    def __init__(self, targ:str, w1:str, w2:str, And:bool) -> None:
        self.targetWire = targ
        self.wire1 = w1
        self.wire2 = w2
        self.And = And

    def CarryInstruction(self):
        global Wires
        Wires[self.targetWire] = Wires[self.wire1] & Wires[self.wire2]

    def AddToDictionary(self):
        global Wires
        Wires[self.targetWire] = 0
        Wires[self.wire1] = 0
        Wires[self.wire2] = 0

class BitwiseLRShift(Instruction):
    wire:str
    shiftAmount:int
    shiftLeft:bool

    def __init__(self, targ:str, w1:str, shiftAmount:int, shiftLeft:bool) -> None:
        self.targetWire = targ
        self.wire = w1
        self.shiftAmount = shiftAmount
        self.shiftLeft = shiftLeft

    def CarryInstruction(self):
        global Wires
        if self.shiftLeft:
            Wires[self.targetWire] = Wires[self.wire] << self.shiftAmount
        else:
            Wires[self.targetWire] = Wires[self.wire] >> self.shiftAmount

        
    def AddToDictionary(self):
        global Wires
        Wires[self.targetWire] = 0
        Wires[self.wire] = 0

class Transfer(Instruction):
    wire:str
    complement:bool

    def __init__(self, targ:str, w:str, complement:bool=False) -> None:
        self.targetWire = targ
        self.wire = w
        self.complement = complement

    def CarryInstruction(self):
        global Wires
        Wires[self.targetWire] = Wires[self.wire] if not self.complement else Wires[self.wire]^ 65535

    def AddToDictionary(self):
        global Wires
        Wires[self.targetWire] = 0
        Wires[self.wire] = 0


def MatchInstruction(inp:str) -> Instruction:
    targetWire:str

    if endMatch := re.search(r"-> (\w+)", inp):
        targetWire = endMatch.group(1)
    else: 
        targetWire=""
        print("ERRRRROORRRRRR")

    if TwoWireMatch := re.match(r"(\w+) (AND|OR) (\w+)",inp):
        return BitwiseAndOr(
            targetWire, 
            str(TwoWireMatch.group(1)), 
            str(TwoWireMatch.group(3)), 
            True if (TwoWireMatch.group(2) == "AND") else False
        )
    if TwoWireMatch := re.match(r"(\w+) (LSHIFT|RSHIFT) (\w+)",inp):
        return BitwiseLRShift(
            targetWire, 
            str(TwoWireMatch.group(1)), 
            int(TwoWireMatch.group(3)), 
            True if (TwoWireMatch.group(2) == "LSHIFT") else False
        )
    elif signalMatch := re.match(r"(\d+) -> \w+",inp):
        return NumSignal(
            targetWire, int(signalMatch.group(1))
        )
    elif transferMatch := re.match(r"(\w+) -> \w+",inp):
        return Transfer(
            targetWire, str(transferMatch.group(1))
        )
    elif complementMatch := re.match(r"NOT (\w+)",inp):
        return Transfer(
            targetWire, str(complementMatch.group(1)), True
        )

    return NumSignal("ERROR", 404)

def Main():
    global Wires
    Orders:list[Instruction] = [MatchInstruction(n) for n in ReadFile()]
    for I in Orders:
        I.AddToDictionary()
    for I in Orders:
        I.CarryInstruction()
    print(Wires)
    print(Wires["a"])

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