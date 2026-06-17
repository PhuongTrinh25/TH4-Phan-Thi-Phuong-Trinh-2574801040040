a = [5, 2, 4, 1, 3]
compare = 0
n = len(a)
for i in range(n - 1):
    min_idx = i
    for j in range(i + 1, n):
        compare += 1
        if a[j] < a[min_idx]:
            min_idx = j
    a[i], a[min_idx] = a[min_idx], a[i]

print("So lan so sanh:", compare)