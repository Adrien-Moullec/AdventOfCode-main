import os

numberList1 = []
numberList2 = []
textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

for line in textOpen:
    firstNum = True
    numString1 = ""
    numString2 = ""
    for n in line:
        if (firstNum):
            if (n != " "):
                numString1=numString1+str(n)
            else:
                firstNum = False
        else:
            if (n != " " and n != "\n"):
                numString2=numString2+str(n)
    numberList1.append(int(numString1))
    numberList2.append(int(numString2))

totalScore = 0

for n in range(len(numberList1)):
    totalScore += numberList1[n] * numberList2.count(numberList1[n])
print(totalScore)