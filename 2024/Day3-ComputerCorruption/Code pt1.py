import os
import re

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
multList = [[],[]]

baseText="mul(,)"

def Main():
    ExtractText()

def StringCleaner(extractedString = str):
    comCount=0
    num1=""
    num2=""
    #print(extractedString[4:])
    if extractedString[:4]=="mul(":
        for n in extractedString[4:]:
            if n.isnumeric() and comCount==0:
                num1+=n
            elif n.isnumeric() and comCount==1:
                num2+=n
            elif n==",":
                comCount+=1
    if comCount>1 or num1=="" or num2=="":
        return [0,0]
        
    
    else:
        return [int(num1),int(num2)]
    


def ExtractText():
    for line in textOpen:
        multString = ""

        for n in line:
            if n == "m" and multString=="":
                multString="m"
            elif n == "u" and multString=="m":
                multString="mu"
            elif n == "l" and multString=="mu":
                multString="mul"
            elif n == "(" and multString=="mul":
                multString="mul("
            elif n.isnumeric() and multString[:4]=="mul(":
                multString += str(n)
            elif n=="," and multString[:4]=="mul(" and not re.search(",",multString):
                multString += str(n)
            elif n==")" and multString[:4]=="mul(":
                getVals = StringCleaner(multString)
                if getVals[0]!="" and getVals[1]!="":
                    multList[0].append(getVals[0])
                    multList[1].append(getVals[1])
                multString=""       
            else:
                multString=""
    
    totalMult = 0
    for i in range(len(multList[0])):
        multipliedListItems = multList[0][i]*multList[1][i]
        totalMult+=multipliedListItems

    print(totalMult)


Main()