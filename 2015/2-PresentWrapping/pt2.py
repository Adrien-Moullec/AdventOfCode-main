import os 
dir_path = os.path.dirname(os.path.realpath(__file__))

sumArea=0

currentSide=1
length=''
width=''
height=''
temp=''

def FindSmallestPerimeter(length:int, width:int, height:int):
    smallest = float('inf')
    if ((2*(length+width))<smallest):
        smallest=2*(length+width)
    if ((2*(length+height))<smallest):
        smallest=2*(length+height)
    if ((2*(width+height))<smallest):
        smallest=2*(width+height)
    return smallest

def CalculateWPArea():    

    sumArea=0

    currentSide=1
    length=''
    width=''
    height=''
    temp=''
    with open (str(dir_path)+"/Dimensions.txt",'r') as text:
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
            sumArea += (int(length)*int(width)*int(height)) + int(FindSmallestPerimeter(int(length),int(width),int(height)))
            print(sumArea)
            

if __name__ == "__main__":
    CalculateWPArea()