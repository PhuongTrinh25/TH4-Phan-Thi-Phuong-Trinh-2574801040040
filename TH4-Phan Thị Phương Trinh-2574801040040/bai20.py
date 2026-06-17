a = [9, 8, 3, 7, 5, 6, 4, 1]
gap = len(a) // 2
while gap > 0:
    for i in range(gap, len(a)):
        temp = a[i]
        j = i
        while j >= gap and a[j - gap] > temp:
            a[j] = a[j - gap]
            j -= gap
        a[j] = temp
    print("Gap =", gap, ":", a)
    gap //= 2

print("Mang sau sap xep:", a)