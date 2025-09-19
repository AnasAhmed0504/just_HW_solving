num = int(input("Enter a number: "))

digit1 = num % 10
num //= 10

digit2 = num % 10
num //= 10

digit3 = num % 10
num //= 10


print(digit1 + digit2 + digit3)