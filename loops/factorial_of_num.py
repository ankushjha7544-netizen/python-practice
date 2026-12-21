num = int(input("Enter the number"))
if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    factorial = 1

    while num != 0:
        factorial *= num
        num -= 1

    print("Factorial:", factorial)


