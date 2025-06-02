hexDict = {
    '0000' : '0',
    '0001' : '1',
    '0010' : '2',
    '0011' : '3',
    '0100' : '4',
    '0101' : '5',
    '0110' : '6',
    '0111' : '7',
    '1000' : '8',
    '1001' : '9',
    '1010' : 'A',
    '1011' : 'B',
    '1100' : 'C',
    '1101' : 'D',
    '1110' : 'E',
    '1111' : 'F',
}

#So far binary output, need hexadecimal
def MD5Converter(characters=str):
    MD5Solution = ''.join(format(ord(i), '08b') for i in characters)
    print(len(MD5Solution))

    count=-64

    while (count<len(MD5Solution)):
        count+=512
        print("Added")
    count=count+64

    MD5Solution+='1'
    for n in range(0,count-(len(characters)*8)-1):
        MD5Solution+='0'
    MD5Solution= str(MD5Solution[:-len('{0:08b}'.format(len(characters)*8))]) + str('{0:08b}'.format(len(characters)*8))

    
    #print(MD5Solution)
    #return str(MD5Solution) == '01010100011010000110010101111001001000000110000101110010011001010010000001100100011001010111010001100101011100100110110101101001011011100110100101110011011101000110100101100011100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010110000'
    MD5=''
    print(len(MD5Solution))
    for p in range(0,len(MD5Solution),4):
        MD5 += hexDict[MD5Solution[p:p+4]]
    print(MD5)


print(MD5Converter('They are deterministic'))
checker=''
count=0