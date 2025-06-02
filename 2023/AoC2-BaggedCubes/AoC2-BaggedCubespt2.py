import os
import copy

red=0
green=0
blue=0
powerSum=0
with open (os.path.dirname(os.path.realpath(__file__))+'\GameValues.txt','r') as text:

    powerSum=0

    for line in text:        
        power=0

        number=''
        red=0
        green=0
        blue=0
        smallestRed=0
        smallestGreen=0
        smallestBlue=0

        for n in line[7:]:
            if (n.isnumeric()):
                number=number+str(n)
            elif (number!=''): #if number is something
                if (n == 'b'):
                    blue = int(number)
                    number=''
                elif (n=='g'):
                    green = int(number)
                    number=''
                elif (n=='r'):
                    red = int(number)
                    number=''
            elif(n==';'):
                if (green>smallestGreen):
                    smallestGreen=green
                if (blue>smallestBlue):
                    smallestBlue=blue
                if (red>smallestRed):
                    smallestRed=red
        if (green>smallestGreen):
            smallestGreen=green
        if (blue>smallestBlue):
            smallestBlue=blue
        if (red>smallestRed):
            smallestRed=red
        print(str(smallestRed)+str(smallestBlue)+str(smallestGreen))
        powerSum+=(smallestRed*smallestBlue*smallestGreen)

                
print(powerSum)