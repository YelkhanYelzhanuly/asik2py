digits = [int(x) for x in input()]

if sum(digits[:3]) == sum(digits[3:]):
    print("YES")
else:
    print("NO")