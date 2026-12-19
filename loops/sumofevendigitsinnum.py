num=int(input("enter the number"))
digit=0
Sum=0
while num>0:
    digit=num%10
    if digit%2==0:
        Sum+=digit
    num=num//10
print(Sum)