numberOfDigits = 0
sum = 0
mx = -1E9
mn = 1E9
sumOfOddNumbers = 0

while True:
    n = int(input())

    if n == 0:
        break

    numberOfDigits += 1
    sum += n
    mx = max(mx, n)
    mn = min(mn, n)

    if(n % 2 != 0):
        sumOfOddNumbers += n

print(sum)
print(sum / numberOfDigits)
print(mx)
print(mn)
print(sumOfOddNumbers)