#Had to look up answer for part two
#come back and look at logic of part 2

#     (AX * PY) - (AY * PX)
#    -----------------------
#     (AX * BY) - (AY * BX)

import re
from collections import namedtuple
import os

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

re_button = re.compile(r"Button (?P<button>[AB]): X\+(?P<x>\d+), Y\+(?P<y>\d+)")
re_prize = re.compile(r"Prize: X=(?P<x>\d+), Y=(?P<y>\d+)")
 
Button = namedtuple("Button", ["name", "x", "y", "cost"])
Prize = namedtuple("Prize", ["x", "y"])
Machine = namedtuple("Machine", ["A", "B", "prize"])
 
def finna_map(section: str) -> Machine:
    lines = section.split("\n")
    a_button = re.match(re_button, lines[0]).groupdict()
    a_button = Button(a_button["button"], int(a_button["x"]), int(a_button["y"]), 3)
 
    b_button = re.match(re_button, lines[1])
    b_button = Button(b_button["button"], int(b_button["x"]), int(b_button["y"]), 1)
 
    prize = re.match(re_prize, lines[2].strip()).groups()
    prize = Prize(int(prize[0])+10000000000000, int(prize[1])+10000000000000)
 
    return Machine(a_button, b_button, prize)

def calculate_cost(machine: Machine) -> int:
    print(machine)
    a_presses = (machine.A.x * machine.prize.y - machine.A.y * machine.prize.x) / (
        machine.A.x * machine.B.y - machine.A.y * machine.B.x
    )
    print((machine.A.x * machine.B.y - machine.A.y * machine.B.x))
    b_presses = (machine.prize.x - a_presses * machine.B.x) / machine.A.x    
    print(b_presses)
    if int(a_presses) == a_presses and int(b_presses) == b_presses:
        print(int(a_presses) + 3 * int(b_presses))
        return int(a_presses) + 3 * int(b_presses)
 
    return 0

def GetSmallerVal(val1,val2):
    if val1<val2:
        return val1
    else:
        return val2

if __name__ == "__main__":
    Machines = []
    totalCost = 0
    count = 0
    for n in range(0,len(textOpen),4):
        Machines.append(finna_map(textOpen[n]+textOpen[n+1]+textOpen[n+2]))
    for m in Machines:
        totalCost += calculate_cost(m)
    print(totalCost)