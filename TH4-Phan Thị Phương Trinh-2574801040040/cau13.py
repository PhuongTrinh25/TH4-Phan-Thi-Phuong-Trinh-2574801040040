a = [('An',8), ('Ba',5)]
for i in range(len(a)-1):
    min_idx = i
    for j in range(i+1, len(a)):
        if a[j][1] < a[min_idx][1]:
            min_idx = j
    a[i], a[min_idx] = a[min_idx], a[i]

print(a)