print("===================================================")
print("   KIOSK TIẾP NHẬN VÀ KHAI BÁO Y TẾ")
print("===================================================")
print("Xin vui long nhap thong tin theo huong dan.\n")

# Thong tin ca nhan
patient_code = input("Nhập mã bệnh nhân (Vi du: BN001): ")
patient_name = input("Nhập họ và tên đầy đủ: ")
patient_age_str = input("Nhập tuổi bằng số nguyên (Vi du: 25): ")
patient_gender = input("Nhập giới tính (Nam/Nu): ")

# Chi so sinh hieu
body_temperature_str = input("Nhập nhiệt độ cơ thể bằng số thực (Vi du: 37.5): ")
heart_rate_str = input("Nhập nhịp tim bằng số nguyên  (Vi du: 80): ")
body_weight_str = input("Nhập cân nặng bằng kg (Vi du: 55.5): ")

#  ép kiểu dữ liệu
patient_age = int(patient_age_str)
body_temperature = float(body_temperature_str)
heart_rate = int(heart_rate_str)
body_weight = float(body_weight_str)
patient_age

# In phiếu khám bệnh điện tử
print("===================================================")
print("         PHIEU KHAM BENH DIEN TU")
print("===================================================")
print("Ma benh nhan      :", patient_code)
print("Ho ten benh nhan  :", patient_name)
print("Tuoi              :", patient_age)
print("Gioi tinh         :", patient_gender)
print("-----------------------------------------------")
print("Nhiet do co the   :", body_temperature, "do C")
print("Nhip tim          :", heart_rate, "nhip/phut")
print("Can nang          :", body_weight, "kg")
print("===================================================")
print("Thong bao: Du lieu hop le. He thong san sang tiep")
print("nhan va ket noi den Monitor trung tam.")
print("===================================================")

# log hệ thống để kiểm tra kiểu dữ liệu đã được chuẩn hóa đúng hay chưa .

print("===================================================")
print("              SYSTEM LOG")
print("===================================================")
print("patient_code      :", type(patient_code))
print("patient_name      :", type(patient_name))
print("patient_age       :", type(patient_age))
print("patient_gender    :", type(patient_gender))
print("body_temperature  :", type(body_temperature))
print("heart_rate        :", type(heart_rate))
print("body_weight       :", type(body_weight))
print("===================================================")
print("Kiem tra chuan hoa du lieu thanh cong.")
print("===================================================")
