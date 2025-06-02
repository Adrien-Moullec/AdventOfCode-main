import os
import copy

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
reports = []

def Main(file=[]):
    reports = GetReports(file)
    totalSafeReports = CheckReports(reports)

    print("Safe reports = "+str(totalSafeReports[0])+", Unsafe = "+str(totalSafeReports[1]))
    #not 633, Also answer here is one less than actual answer for some reason

def GetReports(fileInp=[]):
    r=[]
    for line in fileInp:
        num = ""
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

        r.append(listNum)
    return r

def CheckReports(allReports=[]):
    safeNum = [0,0]

    for report in allReports:
        foundSol = False
        if (IsReportSafe(report)):
            safeNum[0] += 1
            foundSol=True
        else:
            for n in report:
                newCheckSol = copy.deepcopy(report)
                newCheckSol.remove(n)
                if(IsReportSafe(newCheckSol)):
                    safeNum[0] += 1
                    foundSol=True
                    break
        
        if (not foundSol):
            safeNum[1]+=1

    return safeNum

    
def IsReportSafe(report=[]):
    isGoingUp = False
    isGoingDown = False

    for i in range(len(report)-1):
        gap = report[i+1]-report[i]
        if (gap>0):
            isGoingUp = True
        if (gap<0):
            isGoingDown = True
        if (gap==0 or not (gap <= 3 and gap >= -3)):
            return False           
    if (isGoingUp and isGoingDown):
        return False
    return True


Main(textOpen)