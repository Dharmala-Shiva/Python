n=int(input("enter a number to convert to hexadecimal"))
result=[]
while(n>0):
    r=n%16
    result.append(r)
    n=n//16
length=len(result)-1
#print(length)   
while length>=0:
    if result[length]>=10 and result[length]<=15:
        if result[length]==10:
            print('A',end='')
        elif result[length]==11:
            print('B',end='')
        elif result[length]==12:
            print('C',end='')
        elif result[length]==13:
            print('D',end='')
        elif result[length]==14:
            print('E',end='')
        else:
            print('F',end='') 
    else:
         print(result[length],end='') 
    length=length-1 
    
    