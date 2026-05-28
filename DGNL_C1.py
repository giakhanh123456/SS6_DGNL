# Câu 1:
unit_price = int(input("Nhập đơn giá: "))
quantity = int(input("Nhập số lượng: "))

total = unit_price * quantity

if total > 1000000:
    total = total * 0.9
    
print("Số tiền phải thanh toán là:", total)
