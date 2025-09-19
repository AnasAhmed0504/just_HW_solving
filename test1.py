num = int(input("Enter a number: "))

is_even1 = num % 2 == 0

division = num / 2
division = division - int(division)

is_even2 = division == 0

last_digit = num % 10
is_even3 = last_digit == 0 or last_digit  == 2 or last_digit == 4 or last_digit == 6 or last_digit == 8

print(is_even1, is_even2, is_even3)