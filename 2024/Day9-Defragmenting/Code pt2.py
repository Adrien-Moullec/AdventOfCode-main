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

def MoveNumbers():
    global fragLine

    number = -1
    numberCount = 0    

    #outText=""
    #for u in fragLine:
        #outText+=u
    #print(outText)

    for rightPos in range(len(fragLine)-1,-1,-1):
        print(str(rightPos)+"/"+str(len(fragLine)-1))
        if number == -1 and fragLine[rightPos].isnumeric():
            #print("New num found - "+str(fragLine[rightPos]))
            number = int(fragLine[rightPos])
            numberCount = 1
        elif str(number) == fragLine[rightPos]:
            numberCount+=1
            #print("Still same num - "+str(fragLine[rightPos])+", count = "+str(numberCount)+", space = "+str(rightPos))
        elif str(number) != fragLine[rightPos] and number!=-1:
            #print("Number - "+str(number)+" with count - "+str(numberCount)+", new thing = "+str(fragLine[rightPos]))
            TryMoveValues(str(number), numberCount, rightPos)
            if fragLine[rightPos]==".":
                number=-1
                numberCount=0
            else:
                number=fragLine[rightPos]
                numberCount=1
        elif fragLine[rightPos]==".":
            pass
            #print("Line item is .") 

def TryMoveValues(num=str, count=int, right=int):
    global fragLine
    dotCount=0
    for leftPos in range(right+2):
        #print(fragLine[leftPos])
        if fragLine[leftPos]==".":
            dotCount+=1
            #print(dotCount)
            if dotCount==count:
                #print("Found count of "+ str(count))
                for i in range(leftPos,leftPos-count,-1):
                    fragLine[i]=num
                for u in range(right+1,right+count+1):
                    fragLine[u]="."                    
                #outText=""
                #for u in fragLine:
                    #outText+=u
                #print(outText)
                return
        else:
            #print("Found "+str(fragLine[right]))
            dotCount=0
    #print("No space found")

def CheckSum():
    global fragLine
    sum = 0

    for n in range(len(fragLine)):
        if fragLine[n].isnumeric():
            sum+=(n*int(fragLine[n]))
    
    #outText=""
    #for u in fragLine:
        #outText+=u
    #print(outText)
    print(sum)

    
if __name__ == "__main__":
    Main()
