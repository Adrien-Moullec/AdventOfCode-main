
sumArea=0

currentSide=1
length=''
width=''
height=''
temp=''

def FindSmallestArea(length=int, width=int, height=int):
    smallest = float('inf')
    if ((length*width)<smallest):
        smallest=length*width
    if ((length*height)<smallest):
        smallest=length*height
    if ((width*height)<smallest):
        smallest=width*height
    return smallest

with open ('C:\Current Projects\AdventOfCode/2015\AoC2-PresentSA\dimensions.txt','r') as text:
    for line in text:
        currentSide=1
        length=''
        width=''
        height=''

        for n in line:
            if (n != "x"):
                match currentSide:
                    case int(1):
                        length += str(n)
                    case int(2):
                        width += str(n)
                    case int(3):
                        height += str(n)
            elif (n == "x"):
                currentSide+=1

        print(str(length)+" x "+str(width)+" x "+str(height))
        sumArea += 2*((int(length)*int(width)) + (int(length)*int(height)) + (int(height)*int(width))) + int(FindSmallestArea(int(length),int(width),int(height)))
        print(sumArea)

