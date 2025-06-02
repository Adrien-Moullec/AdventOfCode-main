import os
import copy

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
f = open(os.path.dirname(os.path.realpath(__file__))+'/Output.txt','w')

fragLine = []

def Main():
    ExtractInfo()
    MoveNumbers()
    CheckSum()

def ExtractInfo():
    global fragLine

    writeChar=""
    flipflop=True
    id = -1

    for n in textOpen[0]:
        if flipflop:
            id+=1
            writeChar=id
        else:
            writeChar="."
        flipflop = not flipflop
        for i in range(int(n)):
            fragLine.append(str(writeChar))
    #print(fragLine)

def MoveNumbers():
    global fragLine

    for rightPos in range(len(fragLine)-1,-1,-1):
        for leftPos in range(rightPos+1):
            if str(fragLine[leftPos])=="." and str(fragLine[rightPos])!=".":
                fragLine[leftPos]=str(fragLine[rightPos])
                fragLine[rightPos]="."
                break
    #print(fragLine)

def CheckSum():
    global fragLine
    sum = 0

    for n in range(len(fragLine)):
        if fragLine[n].isnumeric():
            sum+=(n*int(fragLine[n]))
        else:
            break
    print(sum)
    
if __name__ == "__main__":
    Main()
