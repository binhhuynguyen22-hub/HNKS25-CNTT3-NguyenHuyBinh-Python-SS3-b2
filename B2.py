print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT -)- ")

# Vòng Lặp chạy dung 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ Liệu
working_days = int (input ("Nhập số ngày công trong tháng: "))

# Kiểm tra điều kiện
if working_days == 0:
    print ("CANH BAO: Nhân vien nghi ca thang. Khong xet duyet thường.")

bonus_amount = working_days * 200000
print("-> Đã gui Email: Chuc mung nhan duoc", bonus_amount, "VND tien thưong!")

print ("Đã hoan tat qua trình duyệt thường cho 3 nhân viên!")
#phân tích lỗi

# hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã cảnh báo vì
# phần tính thưởng và gửi email không được đặt trong khối lệnh else nên khi điều kiện if đúng thì vẫn sẽ thực hiện phần tính thưởng và gửi email

# sửa code 
print(" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT -)- ")
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, " -- ")
    working_days = int (input ("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print ("CANH BAO: Nhân viên nghỉ cả tháng. không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("Đã gửi Email: Chúc mừng nhân viên nhận được", bonus_amount, "VND tiền thưởng!")

print ("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

