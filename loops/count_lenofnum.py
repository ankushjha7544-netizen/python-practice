#Count the number of digits in a number entered by the user.
num=int(input("enter the number"))
temp=0
while num>0:
    num=num//10
    temp+=1
print(temp)
