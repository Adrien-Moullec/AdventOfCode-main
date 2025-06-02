import os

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
for line in text:
    number=''
    specialCharacter = line[4]
    isWinningNumbers=True
    count+=1
    numbers.append([])
    numbers[count].append([]) 
    numbers[count].append([])

    for n in line[9:]:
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
for numberLine in numbers:
    winningNumbers=0
    for item in numberLine[1]:
        if numberLine[0].__contains__(item):
            winningNumbers+=1
            print(str(item)+" Cntained")
    totalPoints += DoubleFactory(winningNumbers)
    print(totalPoints)