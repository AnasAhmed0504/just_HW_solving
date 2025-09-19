days = int(input('Enter a number: '))

years = days // 360
days %= 360

months = days // 30
days %= 30

print(years, months, days)