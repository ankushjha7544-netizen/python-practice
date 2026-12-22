num = int(input("Enter the number: "))

i = 2
is_prime = True

if num <= 1:
    is_prime = False
else:
    while i < num:
        if num % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print("Prime number")
else:
    print("Not a prime number")