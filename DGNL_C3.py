# Câu 3:
total_quantity = 0
number_of_boxes = 3
count_boxes = 0

for i in range(1, number_of_boxes + 1):
    amoute = int(input(f"Nhập số lượng thùng hàng thứ {i}: "))
    if amoute < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif amoute == 0:
        break;
    else:
        total_quantity += amoute
        count_boxes += 1

print("Tổng số thùng hàng hợp lệ đã đếm:", count_boxes)
print("Tổng số lượng sản phẩm thu được:", total_quantity)