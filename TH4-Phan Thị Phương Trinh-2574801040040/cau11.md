a = [(2,'a'), (2,'b'), (1,'c')]
Ban đầu: [(2,'a'), (2,'b'), (1,'c')]
Vòng 1
Tìm phần tử nhỏ nhất: (1,'c')
Hoán đổi với phần tử đầu: [(1,'c'), (2,'b'), (2,'a')]
Nhận xét
Ban đầu: (2,'a') đứng trước (2,'b')
Sau khi sắp xếp: (2,'b') đứng trước (2,'a')
Thứ tự của hai phần tử có cùng khóa 2 đã bị thay đổi.

=> Selection Sort không ổn định (unstable).
Vì khi hoán đổi phần tử nhỏ nhất với phần tử đầu của đoạn chưa sắp xếp,
các phần tử có cùng khóa có thể bị đảo thứ tự tương đối.