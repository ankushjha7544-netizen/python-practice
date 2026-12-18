num=int(input("enter the number"))
reverse=0
while num>0:
    reverse=10*reverse+(num%10)
    num=num//10
print (reverse)
