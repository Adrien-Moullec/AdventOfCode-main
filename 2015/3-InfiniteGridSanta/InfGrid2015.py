import os 
dir_path = os.path.dirname(os.path.realpath(__file__))

class Person():
    def __str__(self) -> str:
        return str(self.xPos)+"-"+str(self.yPos)
    
    xPos:int=0
    yPos:int=0


def ReadLines() -> str:
    with open (str(dir_path)+"/Directions.txt",'r') as text:
        for line in text:
            return line
        return ""
    
def InfiniteGridSolver(inputs:str,peopleNum:int) -> int:
    if peopleNum <= 0 or peopleNum >= 3:
        return -1
    
    people:list[Person] = [Person() for _ in range(peopleNum)]
    currentId = 0
    coordinateList={str(Person())}

    for n in inputs:
        AdjustCoordinate(people[currentId],n)
        coordinateList.add(str(people[currentId]))
        currentId = (currentId + 1) % (peopleNum)
    return(len(coordinateList))

def AdjustCoordinate(person:Person, char:str):
        if (char=='^'):
            person.yPos+=1
        elif (char=='>'):
            person.xPos+=1
        elif (char=='v'):
            person.yPos-=1
        elif (char=='<'):
            person.xPos-=1

if __name__ == "__main__":    
    print(InfiniteGridSolver(ReadLines(),int(input("Number of alternating Santas: "))))