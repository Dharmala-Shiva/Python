'''
n=int(input("enter a number"))
for i in range (n):
    print(str(i+1) * n)
'''
n=int(input("enter a number"))
'''
for i in range(n):
    print(str(n)*n)
print()

for i in range(n):
    for j in range(n):
        print('A',end='')
    print()

for i in range (n):
    #for j in range(n):
    print(str(n-i)*n,end='')
    print()

for i in range(n):
    for j in range(i):
        print(j,end='')
    print()

for i in range (n):
    for j in range(n-i):
        print(i+1,end='')
    print()   
   ''' 
for i in range (n):
    print(' '*(n-i-1),end=' ')
    for j in range(i+1):
        print(chr(64+n-j),end=' ')
    print()