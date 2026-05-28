# Câu 2:
password = "123456"

for i in range(1, 5):
    if i == 4:
        print("tài khoản bị khoá")
        break
    
    input_password = input("Vui lòng nhập mật khẩu: ")
    
    if input_password == password:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, Vui lòng nhập lại")
        continue
