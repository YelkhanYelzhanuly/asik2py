numberOfDigits = 0;
sum = 0;

while True:
    n = int(input())

    if n == 0:
        break

    numberOfDigits += 1
    sum += n

print(sum)
print(sum / numberOfDigits)