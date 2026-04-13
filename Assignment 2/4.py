L = [[1, 2], [3, 4], [5]]

flat = []

for sublist in L:
    for num in sublist:
        flat.append(num)

print(flat)