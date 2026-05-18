print (" --- Kiosk Tiếp nhận và Khai báo Y tế -- ");
full_name = str(input("Nhập họ và tên: "));
patient_code = str(input("Nhập mã bệnh nhân: "));
patient_temparature = float(input("Nhập nhiệt độ cơ thể: "));
heart_rate = int(input("Nhập nhịp tim / phút: "));
weight = float(input("Nhập cân nặng bệnh nhân : "));

print("---  Phiếu Khám Bệnh Điện Tử ---");
print("Họ và tên: ", full_name);
print("Kiểu dữ liệu hệ thống ghi nhận: ", type(full_name));
print("Mã bệnh nhân: ", patient_code);
print("Kiểu dữ liệu hệ thống ghi nhận: ", type(patient_code));
print("Nhiệt độ cơ thể: ", patient_temparature , " độ C");
print("Kiểu dữ liệu hệ thống ghi nhận: ", type(patient_temparature));
print("Nhịp tim: ", heart_rate , " nhịp / phút");
print("Kiểu dữ liệu hệ thống ghi nhận: ", type(heart_rate));
print ("Cân nặng dã nhập : " , weight);
print("Kiểu dữ liệu hệ thống ghi nhận: ", type(weight));
