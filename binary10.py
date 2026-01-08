def countSetBits(n):
    count=0
    if(n==0):
        return 0
    else:
        #using recursive
        #return (n&1)+countSetBits(n>>1)
        #without recurisve
        #while(n>0):
         #   count=count+(n&1)
          #  n>>1
        #using bin function
    ans=bin(n)
    return ans.count("1")
n=int(input("enter a number"))
p=countSetBits(n)
print(p)