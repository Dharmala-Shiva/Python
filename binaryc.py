def count(num):
    #print(bin(num))
    binary=bin(num)[2:]
    print(binary)
    print(len(binary))    
    
num=int(input("enter  decimal"))
count(num)
