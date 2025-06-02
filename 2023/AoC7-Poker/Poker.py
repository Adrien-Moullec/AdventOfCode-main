import os

text=[]
hands=[]
bid=[]
winType=[]
winOrder=[]

typeOfWin=[[1,1,1,1,1],[2,1,1,1],[2,2,1],[3,1,1],[3,2],[4,1],[5]]
cardNames=['14','13','12','11','10','9','8','7','6','5','4','3','2']

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/PokerHands.txt','r').readlines()
for line in textOpen:
    text.append(line.replace('\n',''))

def ExtractHand(line=str):
    hand = []
    for n in line[0:5]:
        if (n=='T'):
            hand.append(int(10))
        elif (n=='J'):
            hand.append(int(11))
        elif (n=='Q'):
            hand.append(int(12))
        elif (n=='K'):
            hand.append(int(13))
        elif (n=='A'):
            hand.append(int(14))
        else:
            hand.append(int(n))    
    return hand

def IsBetterHand(ID1,ID2):
    if (winType[ID1] == winType[ID2]):
        for i in range(0,5):



for line in text:
    hands.append(ExtractHand(line))
    bid.append(int(line[6:].replace('\n','')))

count=-1
for hand in hands:
    checked=[]
    count+=1
    winType.append([])
    for n in hand:
        if (not checked.__contains__(n)):
            checked.append(n)
            winType[count].append(hand.count(n))
for x in winType:
    x.sort(reverse=True)
    count=-1
    for p in typeOfWin:
        count+=1
        if (x==p):
            

for n in range(0,len(winType)): #n new hand ID to check in
    for x in winOrder: # #x = all current IDs in list
        




print(hands)
print(bid)
print(winType)


