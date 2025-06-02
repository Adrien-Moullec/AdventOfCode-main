import os
import numpy as np

numbers=[]

def DoubleFactory(number=int):
    temp=1
    for n in range(1,number):
        temp=temp*2
    print("Doubly of "+str(number)+"="+str(temp))
    if (number==0):
        temp=0
    return temp



text = open(os.path.dirname(os.path.realpath(__file__))+'/LotteryNumbers.txt','r')
number=''
isWinningNumbers=True
count=-1
extraCards=[]
for line in text:
    extraCards.append(1)
    number=''
    specialCharacter = line[4]
    isWinningNumbers=True
    count+=1
    numbers.append([])
    numbers[count].append([]) 
    numbers[count].append([])

    for n in line[8:]:
        if (isWinningNumbers):
            if (n.isnumeric()):
                print("is number "+str(n))
                number=number+""+str(n)
                print(number)
            elif (n==' ' and number!=''):
                numbers[count][0].append(number)
                print("Full number = "+str(number))
                number=''
            elif (n=='|'):
                isWinningNumbers=False
            else:
                print(number+"=")
                print("HA")
        elif (not isWinningNumbers):
            if (n.isnumeric()):
                number=number+str(n)
            elif (n==' ' and number!=''):
                numbers[count][1].append(number)
                number=''    
    numbers[count][1].append(number)

totalPoints=0
winningNumbers=0
lineNumber=-1

allWinningNumberTotals=[]
culminatedCards=[]
lineSum=0

for numberLine in numbers:
    (allWinningNumberTotals).append(0)
    culminatedCards.append(1)
    lineNumber+=1
    winningNumbers=0
    print(numberLine)
    for item in numberLine[1]:
        if numberLine[0].__contains__(item):
            (allWinningNumberTotals)[lineNumber]+=1
lineSum=len(culminatedCards)

for n in range(lineSum):
    print(str(n))
    #print("Checking win number sum of card "+str(n))
    #print("Winning numbers of card = "+str(allWinningNumberTotals[n]))
    if (allWinningNumberTotals[n]!=0):
        for m in range(n+1,np.clip(n+allWinningNumberTotals[n]+1,0,lineSum)):
            print("Add "+str(culminatedCards[n])+" to card "+str(m)+", still on card "+str(n))
            culminatedCards[m]+=culminatedCards[n]


print((allWinningNumberTotals))
print(culminatedCards)
print(sum(culminatedCards))