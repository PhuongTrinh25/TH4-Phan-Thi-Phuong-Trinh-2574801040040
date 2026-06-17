a = [-3, 1, -2, 2]
for i in range(len(a)-1):
    min_idx = i
    for j in range(i+1, len(a)):
        if abs(a[j]) < abs(a[min_idx]):
            min_idx = j
    a[i], a[min_idx] = a[min_idx], a[i]

print(a)