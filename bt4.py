print("--- HỆ THỐNG TIẾP NHẬN SINH HIỆU ---\n")

# nhập dữ liệu bệnh nhân
patient_id = input("Nhập mã bệnh nhân: ")
# ép kiểu trực tiếp khi nhập
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")

# i/o: ban đầu khi input nên tất cả các dữ liệu đều ở dạng str
# nên cần ép kiểu để output đc như sau: Mã BN: str, Nhiệt độ: float, Nhịp tim: int
# giải pháp là ép kiểu dữ liệu trước khi nhập như này vd: temperature = float(input("Nhập nhiệt độ cơ thể: "))