input_bill = int(input("Nhập số lượng hóa đơn trong ca: "))
max_value = 0
min_value = 0
for i in range(1, input_bill + 1):
    input_value = int(input(f'Nhập giá trị hóa đơn thứ {i}: '))
    if (i == 1):
        min_value = input_value

    if (input_value > max_value):
        max_value = input_value

    if (input_value < min_value):
        min_value = input_value
print ('=== KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ===')
print (f'Hóa đơn có giá trị cao nhất: {max_value} VNĐ')
print (f'Hóa đơn có giá trị nhỏ nhất: {min_value} VNĐ')