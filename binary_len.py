def count(num):
    print(bin(num))
    binary=bin(num)[2:]
    print(binary)
    a=[]
    i=0
    count=0
    count1=0
    b=int(binary)
    while b>0:
        a.append(b%10)
        b=b//10
    n=len(a)
    for x in a:
        if(x==1):
            count=count+1
        else:
            count1=count1+1
    print("no.of set bits",count)
    print("no.of reset bits",count1)
num=int(input("enter a number in decimal"))
count(num)
