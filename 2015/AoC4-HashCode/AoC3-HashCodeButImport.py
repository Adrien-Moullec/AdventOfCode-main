import hashlib

count=3000000#9958218
continueLoop=True
string='iwrupvqb'
temp=''
while (continueLoop):
    count+=1
    print(count)
    temp=str(string)+str(count)
    md5 = hashlib.md5(temp.encode()).hexdigest()
    if str(md5)[0:6] == '000000':
        break

print(hashlib.md5(temp.encode()).hexdigest())
print(count)
#print(hashlib.md5(temp)[0:4])