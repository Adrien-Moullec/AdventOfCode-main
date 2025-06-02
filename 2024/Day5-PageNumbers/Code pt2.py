import os

textOpen = open(os.path.dirname(os.path.realpath(__file__))+'/Values.txt','r').readlines()
rules=[]
reports=[]

def Main():
    ExtractInfo()
    CheckReports()

def ExtractInfo():
    pageState=0
    for line in textOpen:
        if pageState==0:
            if line=="\n":
                pageState=1
            else:
                rules.append([int(line[:2]),int(line[3:-1])])
        else:
            numString=""
            report = []
            for n in line:
                if n.isnumeric():
                    numString+=str(n)
                else:
                    report.append(int(numString))
                    numString=""
            if (numString != ""):
                report.append(int(numString))
            reports.append(report)

def CheckReports():
    totalCorrectReportScore = 0
    for rep in reports:
        print("-----------REPORT - "+str(rep)+"----------------")
        isRepCorrect = True
        for page1 in range(len(rep)):
            for page2 in range(page1+1,len(rep)):
                if not IsFollowingRules(rep,page1,page2):
                    SwitchPages(rep,page1,page2)
                    isRepCorrect=False
                    print("New order = "+str(rep))
        if not isRepCorrect:
            id=len(rep)
            totalCorrectReportScore+=rep[int(id/2-0.5)]
            print("CorrectReport - "+str(rep[int(id/2-0.5)]))
        else:            
            print("False REPORT!")
    print(totalCorrectReportScore)

def IsFollowingRules(report=[int], pg1Place=int,pg2Place=int):
    for rule in rules:
        if rule[0]==report[pg1Place] and rule[1]==report[pg2Place]:
            if pg1Place < pg2Place:
                print("Rule "+str(rule)+" is followed: "+str(report[pg1Place])+" < "+str(report[pg2Place]))
                return True
            else:
                print("Rule "+str(rule)+" NOT followed: "+str(report[pg1Place])+" > "+str(report[pg2Place]))
                return False
        elif rule[0]==report[pg2Place] and rule[1]==report[pg1Place]:
            if pg2Place < pg1Place:
                print("Rule "+str(rule)+" is followed: "+str(report[pg2Place])+" < "+str(report[pg1Place]))
                return True
            else:
                print("Rule "+str(rule)+" NOT followed: "+str(report[pg2Place])+" > "+str(report[pg1Place]))
                return False
    print("NO RULE - Automatic Success")
    return True
            
def SwitchPages(report=[int], pg1Place=int,pg2Place=int):
    thirdParty = report[pg1Place]
    report[pg1Place] = report[pg2Place]
    report[pg2Place] = thirdParty

if __name__=="__main__":
    Main()
