def setXYBits(n,x,y):
    a=1<<x
    b=1<<y
    result=(a|n)|(b|n)
    return result
n=9
x=1
y=2
s=setXYBits(9,1,2)
print(s)