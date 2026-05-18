# phân tích 
# input: nhập họ tên bệnh nhân, nhập phong khám: kiểu str
# output: hiện: tên bệnh nhân kiểu dữ liệu str, phòng khám kiểu dữ liệu str, mã bệnh nhân kiểu str
# thiết kế
# B1: nhập dữ liệu dùng input() cho nhập tên và phòng khám và lưu lần lượt vào 2 biến tạo.
# b2: muốn mã tự sinh phải khai báo import random đầu code và một biến lưu số random 
# b3: nối chuỗi mã bệnh nhân "BN" + ép kiểu str cho biến random bên trên mình vừa lưu số random
# b4: muốn in ra theo mong muốn dùng print()
# luồng chạy
# bắt đầu chương trình
# nhập tên
# nhập phòng khám
# sinh số ngẫu nhiên 1000 - 9999
# tạo mã "BN" + số ngẫu nhiên
# In phiếu khám
# kết thúc

# code 
import random
name =  input("Nhập họ và tên bệnh nhân: ")
random_number = random.randint(1000, 9999)
medical_clinic = input("Nhập phòng khám:")
patient_id = "BN" + str(random_number)
print("Bệnh nhân:", name, "-", "Mã BA:", patient_id, "-", "Chuyển tới:", medical_clinic)

