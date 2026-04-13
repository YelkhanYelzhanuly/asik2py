sumOfOddNumbers = 0

while True:
    n = int(input())

    if n == 0:
        break

    if(n % 2 != 0):
        sumOfOddNumbers += n

print(sumOfOddNumbers)