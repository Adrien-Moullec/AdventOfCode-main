#Had to look up answer for part one

import re
from collections import namedtuple
import os

# Basic Elememts

# * => repeat the preceding character x (0-> infinite) times. ab*c could be abc,ac,abbc,abbbbc
# + => * but repeat x (1->infinite) times.
# {x} and {x,y} => repeat minimum of x times, maximum of y.
# . => Wildcard character. .* means any character can be used any amount of times.
# ? => optional character. docx? means x might not be there
# ^ => match must start at the beginning of a string. ^\d{3} will match with 901 in 901-1423
# $ => Must match at the end of a string. ^\d{4}=1423 in 901-1423.


# Character Classes:

#\s: matches any whitespace characters such as space and tab.
#\S: matches any non-whitespace characters.
#\d: matches any digit character.
#\D: matches any non-digit characters.
#\w : matches any word character (basically alpha-numeric)
#\W: matches any non-word character.
#\b: matches any word boundary (this would include spaces, dashes, commas, semi-colons, etc.
#[set_of_characters]: Matches any single character in set_of_characters. By default, the match is case-sensitive.


# Set of Characters Examples

# [abc] => match characters in any string.
# [^abc] => match characters that aren't a,b,c in any string.
# [first-last] match any single character in a range. [a-zA-Z] matches any letter.
# Use \ for the actual '+' and '.' characters. \d+[\+-x\*]\d+ will match patterns like "2+2" and "3*9" in "(2+2) * 3*9".
# () Grouping characters to act as a block. ([A-Z]\w+). Any uppercase then any character.
# | => Match if statement. th(e|is|at) matches the, this, that.
# \n backreference => repeat previous (---) expression n times.
# ( ?# comment ) 
# # => comment
# ?P<N>_ => shows 'N' : 'result' when groupdict() is used.

# Functions

# result = re.search (r'\d+', 'The price is 100 dollars') #output: 100
# result = re.match(r'\d+', 'The price is 100 dollars') #output: 100
# print(result.group())
# result = re.findall(r'\d+', 'The price is 100 dollars and 200 cents') #output: ['100','200']
# re.split(r'\s+', 'The rain in Spain') # Output: ['The', 'rain', 'in', 'Spain']
# re.sub(r'\s+', '-', 'The rain in Spain') # Output: 'The-rain-in-Spain'
# re_compiled re.compile(---) => re_compiled can save rules.


# r'(?P<Username>\w+)@(?P<Website>\w+)\.(?P<Domain>\w+)'.groupdict() => {'Username': 'jon', 'Website': 'geekforgeeks', 'Domain': 'org'}
# \b\d{4}-\d{2}-\d{2}\b => Read YYYY-MM-DD
# \b\d{5}\b => 5 digit number

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

re_rotation = re.compile(r"(?P<direction>[LR])(?P<amount>\d+)") 
Rotation = namedtuple("Rotation",["Direction","Amount"])
clickAmount : int = 0

def MapLineToRotations(line:str) -> Rotation:
    rot = re.match(re_rotation, line).groupdict()
    return Rotation(rot["direction"],int(rot["amount"]))

def RotateAmount(rot:Rotation) -> int:
    if (rot.Direction == "R"):
        return rot.Amount
    else:
        return rot.Amount * -1
    
def GetDialNumber(start:int, amount:int) -> int:
    global clickAmount

    val = start + amount
    startVal = val
    usedLeftClick = start == 0

    if val == 0:
        clickAmount+=1
        print("Click start 0")
    while (1==1):
        if val<0:
            val+=100
            if not usedLeftClick:
                print("Click going right")
                clickAmount+=1
                usedLeftClick = False
        elif val>99:
            val-=100
            print("Click going left")
            clickAmount+=1
        else:
            if val==0:
                print("0")
            print(str(start)+" Add "+str(amount)+" = "+str(startVal)+" -> "+str(val))
            return val



if __name__ == "__main__":

    Rotations = []
    currentRotation : int = 50
    for n in textOpen:
        Rotations.append(MapLineToRotations(n))
    for m in Rotations:
        currentRotation = GetDialNumber(currentRotation,RotateAmount(m))
    print("0 Count = "+str(clickAmount))