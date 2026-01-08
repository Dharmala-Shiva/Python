'''s='hello world antunna'
s=s.split()
#print(i[0].upper()+i[1:-1]+i[-1].upper())
#print(s1[0].upper()+s1[1:-1]+s1[-1].upper())
#print(s.upper())
for i in s:
    result=result+s[0:2].upper()+s[2:]+''
print(result)
'''
str=input("enter string")
n=int(input("enter no.of character from left"))
l=len(str)
if n>l:
    print("enter less no.of character")
else:
    print(str[n:])