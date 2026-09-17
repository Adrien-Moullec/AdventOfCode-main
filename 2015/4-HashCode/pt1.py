from hashlib import md5

def GetMd5Hash(input:str) -> bytes:
    m = md5()
    m.update(input.encode('utf-8'))
    md5string=m.digest()
    return md5string

def GetHexadecimalFromBytes(input:bytes) -> str:
    return input.hex()

def CheckIfFirstZeroesMatch(numberOfZeroes:int, hex:str) -> bool:
    return all(n=='0' for n in hex[:numberOfZeroes])


def FindLowestZeroValue(numberOfZeroes:int, code:str) -> int:
    counter:int = 0
    currentHex:str
    while True:
        counter+=1
        currentHex = GetHexadecimalFromBytes(GetMd5Hash(code+str(counter)))        
        print(counter, end='\r')
        if CheckIfFirstZeroesMatch(numberOfZeroes, currentHex):
            print(currentHex)
            return counter

if __name__ == "__main__":
    # 5 or 6 for each challenge
    print("iwrupvqb"+str(FindLowestZeroValue(6,'iwrupvqb')))
#iwrupvqb9958218 = 6
#>>> x = "Hello World!"
#>>> x[2:]
#'llo World!'
#>>> x[:2]
#'He'
#>>> x[:-2]
#'Hello Worl'
#>>> x[-2:]
#'d!'
#>>> x[2:-2]
#'llo Worl'