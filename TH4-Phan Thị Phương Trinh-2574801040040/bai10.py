a = [2, 4, 1, 3]
inversions = 0
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] > a[j]:
            inversions += 1
b = a.copy()
shifts = 0
for i in range(1, len(b)):
    key = b[i]
    j = i - 1
    while j >= 0 and b[j] > key:
        b[j + 1] = b[j]
        shifts += 1
        j -= 1
    b[j + 1] = key

print("Mang ban dau:", a)
print("Mang sau sap xep:", b)
print("So nghich the:", inversions)
print("So shift:", shifts)

if inversions == shifts:
    print("Ket luan: So shift = So nghich the")