patient_name = input("Nhập họ tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print(f"Bệnh nhân: {patient_name} - Mã BA: {medical_code} - Chuyển tới: {department}")
print("\nTiếp nhận bệnh nhân thành công!")

# input : patient_name , medical_code , department đều là kiểu str
# output : thông tin phiếu khám giống định dạng đầu bài 

# hướng xử lý : dùng hàm input để nhập dữ liệu rồi gán vào biến đã tạo , sau đó in ra thông tin phiếu khám 