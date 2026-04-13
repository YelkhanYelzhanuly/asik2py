L = [1, 2, 2, 3, 4, 4, 5]

result = []
for x in L:
    if L.count(x) == 1:
        result.append(x)

print(result)