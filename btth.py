while True:
    num_employees = int(input("Nhập số lượng nhân viên: "))
    if num_employees > 0:
        break  
    print("Số lượng nhân viên phải lớn hơn 0. Vui lòng nhập lại!")

for i in range(num_employees):
    print()  
    
    name = input("Nhập tên nhân viên: ")
    days = int(input("Nhập số ngày làm: "))
    
    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ")
        continue 
        
    if days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue  
        
    print(f"{name}: ", end="")
    for j in range(days):
        print("*", end="")
    print()  
    if days >= 18:
        print("Làm việc chăm chỉ")
    elif days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")