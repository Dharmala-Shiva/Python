s=input("enter a string")
'''counter=0
for i in s:
    counter=counter+1
print("length =",counter)
'''
i=0
count=1
while(i<len(s)):
    #print(s[i],end=' ')
    if(s[i]==' '):
        count=count+1
    i=i+1
print(count)
a=s.split()
print(len(a))