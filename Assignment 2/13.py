L = [2, 7, 11, 15]
target = 9

for i in range(len(L)):
    for j in range(i + 1, len(L)):
        if L[i] + L[j] == target:
            print(L[i], L[j])
