s1, e1, s2, e2 = map(int, input('Enter 2 intervals: ').split())
intervals = []

if s1 <= s2 <= e1:
    intervals.append(s2)

elif  s1 <= e2 <= e1:
    intervals.append(e2)

elif s2 <= s1 <= e2:
    intervals.append(s1)

elif s2 <= e1 <= e2:
    intervals.append(e1)

else:
    intervals.append(-1)

print(intervals)