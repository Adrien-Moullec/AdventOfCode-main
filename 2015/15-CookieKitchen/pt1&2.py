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

def special_permutation(lst, rno, suma):
  return [c for c in tqdm(product(lst, repeat = rno), "Getting Recipes") if sum(c) == suma]

class IngredientValue:
    capacity:int
    durability:int
    flavor:int
    texture:int
    calories:int


    def __init__(self, cap:int, dur:int, flav:int, text:int, cal:int) -> None:
        self.capacity = cap
        self.durability = dur
        self.flavor = flav
        self.texture = text
        self.calories = cal

    def __add__(self, other) -> "IngredientValue":
        if not isinstance(other, IngredientValue):
            return NotImplemented

        return IngredientValue(
            self.capacity + other.capacity,
            self.durability + other.durability,
            self.flavor + other.flavor,
            self.texture + other.texture,
            self.calories + other.calories
        )

    def  __radd__(self, other:"IngredientValue"):
        if other == 0:
            return self
        return self.__add__(other)

    def __str__(self) -> str:
        return("[Cap: "+str(self.capacity)+"\nDur:"+str(self.durability)+"\nFlav:"+str(self.flavor)+"\nText:"+str(self.texture)+"\nCal:"+str(self.calories)+"]")

    def GetValue(self) -> int:
        # PT2: Making sure calories = 500
        if self.capacity < 0 or self.durability < 0 or self.flavor < 0 or self.texture < 0 or self.calories != 500:
            return 0
        return self.capacity * self.durability * self.flavor * self.texture
        


dir_path = os.path.dirname(os.path.realpath(__file__))
ingredients:dict[str,IngredientValue] = {}

def GetInt(dashCheck:str, val:str) -> int:
    if dashCheck=="-":
        return -int(val)
    return int(val)

def ReadFile():
    global ingredients

    with open (str(dir_path)+"/input.txt",'r') as text:
        for line in text:
            if mat := re.match(r"(\w+): capacity (.*)(\d+), durability (.*)(\d+), flavor (.*)(\d+), texture (.*)(\d+), calories (.*)(\d+)",line):
                ingredients[mat.group(1)] = IngredientValue(GetInt(str(mat.group(2)),str(mat.group(3))), GetInt(str(mat.group(4)),str(mat.group(5))), GetInt(str(mat.group(6)),str(mat.group(7))), GetInt(str(mat.group(8)),str(mat.group(9))), GetInt(str(mat.group(10)),str(mat.group(11))))
                
            else:
                print("ERROR")

def GetRecipeValueFromSpoonCount(IngredientRef:IngredientValue, spoons:int) -> IngredientValue:
    return IngredientValue(
        IngredientRef.capacity * spoons,
        IngredientRef.durability * spoons,
        IngredientRef.flavor * spoons,
        IngredientRef.texture * spoons,
        IngredientRef.calories * spoons
    )

def GetRecipeValue(ingredients:list[IngredientValue]) -> int:
    ingSum:IngredientValue = sum(ingredients, IngredientValue(0,0,0,0,0))
    return ingSum.GetValue()


def GetValueOfIngredients(spoonfulAmount:list|tuple) -> int:
    global ingredients
    ingredientVals:list[IngredientValue] = []
    count=-1
    for n in ingredients:
        ingredientVals.append(GetRecipeValueFromSpoonCount(ingredients[n],spoonfulAmount[count := count+1]))
        
    return GetRecipeValue(ingredientVals)
    

def CheckForBestRecipe():
    global ingredients

    allSums = special_permutation(range(100),len(ingredients),100)
    bestScore:int = 0
    for recipe in tqdm(allSums, "Searching solutions"):
        if (score := GetValueOfIngredients(recipe)) > bestScore:
            bestScore = score

    print(bestScore)

def Main():
    global ingredients
    ReadFile()
    CheckForBestRecipe()

if __name__ == "__main__": # 521 too low, 1564 too high
    Main()