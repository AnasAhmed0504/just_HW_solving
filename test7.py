x, s1, e1, s2, e2, s3, e3, = map(int, input('Enter x and 3 intervals: ').split())
intervals = 0

if s1 <= x <= e1:
    intervals += 1

if s2 <= x <= e2:
    intervals += 1

if s3 <= x <= e3:
    intervals += 1

print('Intervals: ', intervals)