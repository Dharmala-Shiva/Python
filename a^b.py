ans =1
b=3
a=2
while b>0:
    if b&1:
        ans=ans*a
    a=a*a
    b=b<<1
print(ans)