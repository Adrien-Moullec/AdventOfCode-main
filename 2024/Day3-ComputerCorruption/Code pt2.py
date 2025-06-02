import os
import re

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
multList = [[],[]]

baseText="mul(,)"

def Main():
    ExtractText()

def StringCleaner(extractedString = str, doMultiplication = bool):
    if not doMultiplication:
        print(extractedString[4:]+" Return nothing")
        return [0,0]

    comCount=0
    num1=""
    num2=""
    if extractedString[:4]=="mul(":
        for n in extractedString[4:]:
            if n.isnumeric() and comCount==0:
                num1+=n
            elif n.isnumeric() and comCount==1:
                num2+=n
            elif n==",":
                comCount+=1
    if comCount>1 or num1=="" or num2=="":
        print(extractedString[4:]+" FailedCheck")
        return [0,0]        
    
    else:
        print(extractedString[4:]+" Success mults")
        return [int(num1),int(num2)]
    


def ExtractText():
    doMult = True
    for line in textOpen:
        multString = ""

        for n in range(len(line)):
            if line[n] == "m" and multString=="":
                multString="m"
            elif line[n] == "u" and multString=="m":
                multString="mu"
            elif line[n] == "l" and multString=="mu":
                multString="mul"
            elif line[n] == "(" and multString=="mul":
                multString="mul("
            elif line[n].isnumeric() and multString[:4]=="mul(":
                multString += str(line[n])
            elif line[n]=="," and multString[:4]=="mul(" and not re.search(",",multString):
                multString += str(line[n])
            elif line[n]==")" and multString[:4]=="mul(":
                getVals = StringCleaner(multString, doMult)
                if getVals[0]!="" and getVals[1]!="":
                    multList[0].append(getVals[0])
                    multList[1].append(getVals[1])
                multString=""
            elif (line[n]=="d"):
                if (line[n:n+7]=="don't()"):
                    print("IsDont")
                    doMult=False
                if (line[n:n+4]=="do()"):
                    doMult=True
                    print("IsDo")
            else:
                multString=""

    
    totalMult = 0
    for i in range(len(multList[0])):
        multipliedListItems = multList[0][i]*multList[1][i]
        totalMult+=multipliedListItems

    print(totalMult)
    #old = 184576302
    #new wrong = 119285584
    #new ? = 118173507


Main()