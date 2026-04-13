d, t1, t2 = map(int, input().split())
v1 = 15 / t1
v2 = (d - 15) / t2

if v1 > v2:
    print("Before")
else:
    print("After")