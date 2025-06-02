words=['one','two','three','four','five','six','seven','eight','nine']

Values=[]
firstDigTemp=-1
lastDigTemp=-1

def FindingValue(line=str, words=[], start=int, finish=int, step=int):
    print("Line = "+str(line))
    number=-1      

    for n in range(start, finish, step):
        count=0
        if (line[n].isnumeric()):
            if (number==-1):
                number=line[n]
                break
        for word in words:
            count+=1
            if (line[n:(n+len(word))] == word):
                if (number==-1):
                    number=count
                    break
        if (number!=-1):
            break
    return number


with open ('C:\Current Projects\AdventOfCode/2023\AoC1-Trebuchet/TrebuchetValues.txt','r') as text:     

    for line in text:
        firstDigTemp = FindingValue(line,words,0,len(line),1)
        lastDigTemp = FindingValue(line,words,len(line)-1,-1,-1)        
        
        print(int(''.join([str(firstDigTemp),str(lastDigTemp)])))
        Values.append(int(''.join([str(firstDigTemp),str(lastDigTemp)])))

print(Values)
print(sum(Values))