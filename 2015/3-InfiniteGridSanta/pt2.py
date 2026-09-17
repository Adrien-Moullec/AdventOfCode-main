import os 
dir_path = os.path.dirname(os.path.realpath(__file__))


def InfiniteGridSolver():
    santa=False
    xCoS=0
    yCoS=0
    xCoR=0
    yCoR=0
    coordinateList=[str(0)+','+str(0)]

    with open (str(dir_path)+"/Directions.txt",'r') as text:
        for line in text:

            for n in line:            
                santa = not santa
                if santa:
                    if (n=='^'):
                        yCoS+=1
                    elif (n=='>'):
                        xCoS+=1
                    elif (n=='v'):
                        yCoS-=1
                    elif (n=='<'):
                        xCoS-=1
                    coordinateList.append(str(xCoS)+','+str(yCoS))
                else:      
                    if (n=='^'):
                        yCoR+=1
                    elif (n=='>'):
                        xCoR+=1
                    elif (n=='v'):
                        yCoR-=1
                    elif (n=='<'):
                        xCoR-=1
                    coordinateList.append(str(xCoR)+','+str(yCoR))
        print(len(list(set(coordinateList))))


if __name__ == "__main__":
    InfiniteGridSolver()