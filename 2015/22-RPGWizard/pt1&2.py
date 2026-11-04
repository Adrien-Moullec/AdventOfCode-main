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
from typing import Callable
from abc import ABC, abstractmethod
from multimethod import multimethod

whatClassHere: list[Callable[[type], None]]

class Mod():
    turns:int
    action:Callable[[], None]

    def __init__(self, turns:int, action:Callable[[],None]) -> None:
        self.turns = turns
        self.action = action

class Stats():
    MaxHealth:int
    hPoints:int
    Damage:int
    Armor:int

    def __init__(self, maxHp:int, dmg:int, arm:int) -> None:
        self.MaxHealth = maxHp
        self.Damage = dmg
        self.Armor = arm

    def SetMaxHealth(self):
        self.hPoints = self.MaxHealth
    
    def __str__(self) -> str:
        return (f"H:{self.MaxHealth}, D:{self.Damage}, A:{self.Armor}")

    def DoDamage(self, damage:int):
        self.hPoints -= max(1, damage-self.Armor)

    def Heal(self, heal:int):
        self.hPoints = min(self.MaxHealth, heal+self.hPoints)
        

class Wizard(Stats):    
    Mana:int

    def __init__(self, maxHp:int, dmg:int, arm:int, mana:int) -> None:
        self.MaxHealth = maxHp
        self.Damage = dmg
        self.Armor = arm

    def MagicMissile(self, boss:"Stats"):
        self.Mana -= 53
        boss.DoDamage(4)

    def Drain(self, boss:"Stats"):
        self.Mana -= 73
        boss.DoDamage(2)
        self.Heal(2)

    def Shield(self, turnModRef:list[Mod]):
        self.Mana -= 113
        #Mod!

    def Poison(self, boss:"Stats"):
        self.Mana -= 173
        #Mod here

    def Recharge(self) -> None:
        self.Mana -= 173
        #Mod here

dir_path = os.path.dirname(os.path.realpath(__file__))
player:Wizard = Wizard(50,0,0,500)
boss:Stats = Stats(71,70,0)
turnMod:list[Mod]


def GetBattleWin(player:Stats) -> bool:
    global boss

    player.SetMaxHealth()
    boss.SetMaxHealth()

    while (boss.hPoints > 0 and player.hPoints > 0):
        boss.hPoints -= max(player.Damage - boss.Armor, 1)
        if boss.hPoints <= 0: break
        player.hPoints -= max(boss.Damage - player.Armor, 1)

    if boss.hPoints <= 0:
        return True
    return False


def Main(): # !8 and !15?
    GetBattleWin(player)


if __name__ == "__main__":
    Main()