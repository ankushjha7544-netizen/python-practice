#checking if the number is palindrome or not
num=int(input("enter the number"))
original_num=num
reverse=0
while num>0:
    reverse=10*reverse+(num%10)
    num=num//10
if original_num==reverse:
    print("palindrome")
else:
    print("not palindrome")


