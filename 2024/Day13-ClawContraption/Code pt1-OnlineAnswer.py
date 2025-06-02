#Had to look up answer for part one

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
    prize = Prize(int(prize[0]), int(prize[1]))
 
    return Machine(a_button, b_button, prize)

def calculate_cost(machine: Machine) -> int:
    """Calculates the cost of finding the prize for a machine
    or 0 if no solution is found in 100 presses for each button.
 
    :param machine Machine for which to calculate the cost
    
    :returns cost of finding the prize
    """
    if 100 * machine.A.x + 100 * machine.B.x < machine.prize.x:
        return 0
    if 100 * machine.A.y + 100 * machine.B.y < machine.prize.y:
        return 0
        
    for a_presses in range(101):
        for b_presses in range(101):
            x = a_presses * machine.A.x + b_presses * machine.B.x
            y = a_presses * machine.A.y + b_presses * machine.B.y
            if (x, y) == machine.prize:
                return machine.A.cost * a_presses + machine.B.cost * b_presses
 
    return 0

if __name__ == "__main__":
    Machines = []
    totalCost = 0
    for n in range(0,len(textOpen),4):
        Machines.append(finna_map(textOpen[n]+textOpen[n+1]+textOpen[n+2]))
    for m in Machines:
        totalCost += calculate_cost(m)
    print(totalCost)