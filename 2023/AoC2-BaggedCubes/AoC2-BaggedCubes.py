import os
import copy

red=0
green=0
blue=0
IDSum=0
with open (os.path.dirname(os.path.realpath(__file__))+'\GameValues.txt','r') as text:


    checkRed=12
    checkGreen=13
    checkBlue=14
    count=0
    IDSum=0
    for line in text:

        isPossible=True
        count+=1

        number=''
        red=0
        green=0
        blue=0
        for n in line[7:]:
            if (n.isnumeric()):
                number=number+str(n)
            elif (number!=''):
                if (n == 'b'):
                    blue = int(number)
                    number=''
                elif (n=='g'):
                    green = int(number)
                    number=''
                elif (n=='r'):
                    red = int(number)
                    number=''

            #Check colours being smaller than colours in hand means it's not possible to have 'check' values
            elif (n==';' and (checkGreen<green or checkBlue<blue or checkRed<red)): #if impossible scenario
                #print('Red = '+str(red)+', Blue = '+str(blue)+', Green = '+str(green)+'. one of these is too big to fit hypothesis.')
                isPossible=False
                break
            elif (n==';'):
                #print('Red = '+str(red)+', Blue = '+str(blue)+', Green = '+str(green)+'. This fits.')
                red=0
                green=0
                blue=0
        if (isPossible):
            if ((checkGreen<green or checkBlue<blue or checkRed<red)): #if impossible scenario
                #print('Red = '+str(red)+', Blue = '+str(blue)+', Green = '+str(green)+'. one of these is too big to fit hypothesis.')
                isPossible=False
            else:
                #print('Red = '+str(red)+', Blue = '+str(blue)+', Green = '+str(green)+'. This fits.')
                red=0
                green=0
                blue=0

        if (isPossible):
            IDSum+=count
            print(count)
print(IDSum)