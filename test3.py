num = int(input('Enter a number: '))

exluding_last3_digits = num // 1000
#removing the last 3 digits

print(exluding_last3_digits % 10)
# then taking the last digit which will be the forth(the one we want)
