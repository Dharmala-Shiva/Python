def OneComplement(n):
    v=[]
    while(n!=0):
        v.append(n%2)
        n=n//2
    v.reverse()
n=int(input("enter a number"))
OneComplement(n)
