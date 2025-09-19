nums = []
for i in range(10):
    num = int(input(f"Enter number {i+1}"))
    nums.append(num)

maximum = max(nums)

print('Maximum: ', maximum)