# Write a program to multiply all digits of a number.
num=int(input("enter the number"))
digit=1
while num>0:
    digit*=num%10
    num=num//10
multiplication=digit
print(multiplication)
