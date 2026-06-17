a = [1, 2, 3]
comparisons = 0
for i in range(1, len(a)):
    key = a[i]
    j = i - 1
    while j >= 0:
        comparisons += 1
        if a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        else:
            break
    a[j + 1] = key

print("Mang sau khi sap xep:", a)
print("So lan so sanh:", comparisons)