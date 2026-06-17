#Do tu phai sang trai
a = [1, 2, 4, 3, 5]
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
print("Mang sau sap xep:", a)
print("So lan so sanh:", comparisons)

#Do tu trai sang phai
a = [1, 2, 4, 3, 5]
comparisons = 0
for i in range(1, len(a)):
    key = a[i]
    pos = i
    for j in range(i):
        comparisons += 1
        if a[j] > key:
            pos = j
            break
    temp = key
    for j in range(i, pos, -1):
        a[j] = a[j - 1]
    a[pos] = temp
print("Mang sau sap xep:", a)
print("So lan so sanh:", comparisons)

# Dò từ phải sang trái hiệu quả hơn vì khi mảng gần sắp xếp, phần tử cần chèn thường nằm gần cuối đoạn đã sắp xếp.
# Ít phép so sánh hơn.
# Thời gian thực tế nhanh hơn.
# Đây là cách được dùng trong Insertion Sort chuẩn.