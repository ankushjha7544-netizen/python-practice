#find if the person is Eligible to vote
Name=input("Enter the name ")
Age=int(input("enter the age"))
if Age>=18:
    print(Name,"is  eligible to vote")
else:
    print(Name,"is not eligible to vote")