#Write a program that counts how many even and odd digits are present in a number.
num=int(input("enter the num"))
digit=0
even_digits=0
odd_digits=0
while num>0:
    digit=num%10
    if digit%2==0:
        even_digits+=1
    else:
        odd_digits+=1
    num=num//10
print("Even digits=",even_digits)
print("Odd digits=",odd_digits)