n=int(input("enter a number"))
k=int(input("enter the bit position to check"))
mask=1<<(k-1)
result=n & k
if result==0:
    print(k,"bit is unset")
else:
    print(k,"bit is set")
    