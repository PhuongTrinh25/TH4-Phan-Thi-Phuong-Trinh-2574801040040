a = [1, 2, 3]
swap = 0
n = len(a)
for i in range(n - 1):
    min_idx = i
    for j in range(i + 1, n):
        if a[j] < a[min_idx]:
            min_idx = j
    if min_idx != i:
        a[i], a[min_idx] = a[min_idx], a[i]
        swap += 1
print(a)
print("So swap:", swap)