import os
import copy

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()

reports = []

reportNum=-1
for line in textOpen:
    num = ""
    reportNum+=1
    listNum = []
    for n in line:
        if (n!=" " and n!="\n"):
            num += str(n)
        else:
            listNum.append(int(num))
            num = ""
    if (num!=""):
        listNum.append(int(num))
        num = ""

    reports.append(listNum)

totalSafeReports = 0

for report in reports:
    isGoingUp = False
    isGoingDown = False    
    isFail = False

    for i in range(len(report)-1):
        gap = report[i+1]-report[i]
        if (gap>0):
            isGoingUp = True
        if (gap<0):
            isGoingDown = True
        if (gap==0 or not (gap <= 3 and gap >= -3)):
            isFail=True
    if (isGoingUp and isGoingDown):
        isFail = True
    if (not isFail):
        totalSafeReports+=1



print(totalSafeReports)