import os
import re
from functools import partial
from tqdm import tqdm
import itertools
import math
from time import sleep
import json
from collections import namedtuple

from itertools import product
from typing import overload, Literal
from functools import reduce

class Stats():
    Amount:int
    Damage:int
    Armor:int

    def __init__(self, amount:int, dmg:int, arm:int) -> None:
        self.Amount = amount
        self.Damage = dmg
        self.Armor = arm
    
    def __add__(self, other):
        if not isinstance(other, Stats):
            return NotImplemented

        return Stats(
            self.Amount + other.Amount,
            self.Damage + other.Damage,
            self.Armor + other.Armor
        )

    def  __radd__(self, other:"Stats"):
        if other == 0:
            return self
        return self.__add__(other)

    def __str__(self) -> str:
        return (f"A:{self.Amount}, D:{self.Damage}, A:{self.Armor}")

dir_path = os.path.dirname(os.path.realpath(__file__))
weapons:dict[str,Stats] = {
    "Dagger": Stats(8,4,0),
    "Shortsword": Stats(10,5,0),
    "Warhammer": Stats(25,6,0),
    "Longsword": Stats(40,7,0),
    "Greataxe": Stats(74,8,0)
}
rings:dict[str,Stats] = {
    "Damage +1": Stats(25,1,0),
    "Damage +2": Stats(50,2,0),
    "Damage +3": Stats(100,3,0),
    "Defense +1": Stats(20,0,1),
    "Defense +2": Stats(40,0,2),
    "Defense +3": Stats(80,0,3)
}
armor:dict[str,Stats] = {
    "Leather": Stats(13,0,1),
    "Chainmail": Stats(31,0,2),
    "Splintmail": Stats(53,0,3),
    "Bandedmail": Stats(75,0,4),
    "Platemail": Stats(102,0,5)
}

player:Stats = Stats(0,0,0)
boss:Stats = Stats(109,8,2)

def Clamp(val:int, minim:int, maxim:int) -> int:
    return max(minim, min(val,maxim))

def GetItemShopCosts(purchases:list[tuple[list[str],dict[str,Stats]]]) -> Stats:
    # n == keys
    return sum([tupleVar[1][n] for tupleVar in purchases for n in tupleVar[0]], Stats(0,0,0))

def GetBattleWin(player:Stats) -> bool:
    global boss

    playerHP = 100
    bossHP = boss.Amount
    #print(f"P:{playerHP}, B:{bossHP}")

    while (bossHP > 0 and playerHP > 0):
        bossHP -= max(player.Damage - boss.Armor, 1)
        if bossHP <= 0: break
        playerHP -= max(boss.Damage - player.Armor, 1)

    if bossHP <= 0:
        return True
    return False

def IterateAllOptions():
    global weapons
    global armor
    global rings

    highestCost = 0
    for weaponN in itertools.combinations(weapons, 1):
        for armorComb in [itertools.combinations(armor, n) for n in range(2)]:
            for armorN in armorComb:
                for ringsComb in [itertools.combinations(rings, n) for n in range(0,3)]:
                    for ringsN in ringsComb:
                        cost = GetItemShopCosts([
                            (list(weaponN),weapons),
                            (list(armorN),armor),
                            (list(ringsN),rings),
                        ])
                        # Pt2: get highest cost for losing instead of lowest cost for winning
                        if not GetBattleWin(cost):
                            if cost.Amount > highestCost:
                                highestCost = cost.Amount
    print(highestCost)
                        


def Main(): # !8 and !15?
    IterateAllOptions()


if __name__ == "__main__":
    Main()