
Values=[]
firstDigTemp=-1
lastDigTemp=-1
with open ('C:\Current Projects\AdventOfCode\AoC1-Trebuchet\TrebuchetValues.txt','r') as text:
    for line in text:
        print("Line = "+str(line))
        firstDigTemp=-1
        lastDigTemp=-1
        for n in line:
            if (n.isnumeric()):
                if (firstDigTemp==-1):
                    print(n)
                    firstDigTemp=n
                elif (firstDigTemp!=-1):
                    print(n)
                    lastDigTemp=n
        if (lastDigTemp==-1):
            lastDigTemp=firstDigTemp
                    
        Values.append(int(''.join([str(firstDigTemp),str(lastDigTemp)])))

print(Values)
print(sum(Values))