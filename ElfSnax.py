import os

cleanList=[]
textList=[]

with open(str(os.path.dirname(os.path.realpath(__file__)))+"\ElfSnax.txt","r") as readFile:
    textList = readFile.readlines()
    cleanList=[]
    for n in range(0,len(textList)):
        cleanList.append(textList[n].replace("\n",""))

#Elf values
elfBag = []
elfBagSum = []
elfInt = -1
newList=True

thing=[]

for n in cleanList:
    if (n == ""):
        newList=True
    elif (newList and n != ""):
        newList=False
        elfInt+=1
        elfBag.append([])
        elfBag[elfInt].append(float(n))
    elif (n != ""):
        elfBag[elfInt].append(float(n))

print(elfBag)

for n in range(len(elfBag)): #0->4
    elfBagSum.append(int(0))
    for m in elfBag[n]: #1000,2000,3000
        #elfBagSum[n] = elfBagSum[n] + m
        elfBagSum[n] = elfBagSum[n] + m
    print("Sum = "+str(elfBagSum[n]))

elfInt=-1
for n in range(len(elfBagSum)):
    if ( elfBagSum[n] > elfBagSum[elfInt]):
        elfInt = n
    
print("Out of "+str(len(elfBag))+" elves, elf No."+str(elfInt+1)+" has the most calories of "+str(elfBagSum[elfInt]))
