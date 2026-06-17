def insertion_sort(arr):
    n= len(arr)
    if n<= 1:
        return #neu mang co 0 hoac 1 phan tu, thi mang da duoc sap xep
    for i in range (1, n):
        key= arr[i]
        j= i- 1
        while (j>= 0 and key <arr[j]):
            #di chuyen cac phan tu lon hon khoa mot vi tri ve phia truoc
            arr[j+ 1]= arr[j]
            j-= 1
        arr[j+ 1]= key

arr= [12, 11, 13, 58, 6, 90, 55]
insertion_sort(arr)
print(arr)