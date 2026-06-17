def binary_search(a, key, left, right):
    comparisons = 0
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if a[mid] > key:
            right = mid - 1
        else:
            left = mid + 1
    return left, comparisons

a = [5, 2, 4, 6, 1]
comparisons = 0
shifts = 0
for i in range(1, len(a)):
    key = a[i]
    pos, c = binary_search(a, key, 0, i - 1)
    comparisons += c
    j = i - 1
    while j >= pos:
        a[j + 1] = a[j]
        shifts += 1
        j -= 1
    a[pos] = key

print("Mang sau khi sap xep:", a)
print("So lan so sanh:", comparisons)
print("So lan dich chuyen:", shifts)