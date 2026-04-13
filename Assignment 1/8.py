mx = -1E9
mn = 1E9

while True:
    n = int(input())

    if n == 0:
        break

    mx = max(mx, n)
    mn = min(mn, n)

print(mx)
print(mn)