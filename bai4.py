patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def standardize_list(list):
    new_list = []
    for record in list:
        record = record.split("-")
        new_list.append(record)
    return new_list

patient_records = standardize_list(patient_records)

'''
*** Chức năng 1: Xem danh sách hồ sơ bệnh án

Yêu cầu: Viết hàm display_records(records) Hàm này sẽ duyệt qua danh sách, dùng hàm tách chuỗi để lấy ra từng thành phần và in ra màn hình dưới dạng bảng căn lề 

'''
def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for index, patient in enumerate(records, start=1):
        print(f"{index}. [{patient[0]}] {patient[1]:<15} | Năm sinh: {patient[2]} | Chẩn đoán: {patient[3]:<15}")

'''
*** Chức năng 2: Thêm hồ sơ bệnh nhân mới

Yêu cầu: Viết hàm add_patient(records). Hỏi người dùng nhập lần lượt: Mã BN, Tên BN, Năm sinh, Chẩn đoán.

Chuẩn hóa dữ liệu:

Mã BN: Viết hoa, xóa khoảng trắng (bn004 ➔ BN004).
Tên BN: Viết hoa chữ cái đầu mỗi từ (lê văn d ➔ Lê Văn D).
Chẩn đoán: Viết hoa chữ cái đầu tiên của câu.
Lưu ý quan trọng: Vì dấu - là ký tự phân cách của hệ thống, nếu người dùng nhập dấu - vào Tên hoặc Chẩn đoán, phải dùng hàm để biến nó thành khoảng trắng trước khi lưu.

Sau khi chuẩn hóa, dùng hàm thích hợp  để ghép 4 thông tin lại thành 1 chuỗi và thêm vào danh sách.
'''
def find_patient_index(id_inp, patient_list):
    for index, patient in enumerate(patient_list):
        if id_inp == patient[0]:
            return index
        
    return -1

def validate_year(year):
    if year.isdigit():
        return True
    else:
        return False

def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, records) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    name_inp = input("Nhập tên bệnh nhân: ").strip().title().replace("-"," ")
    year_inp = input("Nhập năm sinh: ").strip()
    if validate_year(year_inp):
        year_inp = int(year_inp)
    else:
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    sick = input("Nhập chẩn đoán: ").strip().title().replace("-"," ")
    records.append([id_inp, name_inp, year_inp, sick])
    print("Thêm hồ sơ bệnh nhân thành công!")

'''
*** Chức năng 3: Cập nhật chẩn đoán theo Mã BN

Yêu cầu: Viết hàm update_diagnosis(records). Nhập mã bệnh nhân cần cập nhật.

Tìm kiếm trong danh sách. Nếu thấy, cho phép nhập chẩn đoán mới (cũng phải chuẩn hóa chuỗi và xóa ký tự -). 

Do String là bất biến (immutable), học viên phải:

Tách chuỗi cũ thành List
Cập nhật phần tử cuối
Ghép lại thành chuỗi mới
Gán đè chuỗi mới vào vị trí index tương ứng trong danh sách records.
'''
def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    id_inp = input("Nhập mã bệnh nhân: ").strip().upper()
    if  not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, records) == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id_inp}!")
        return
    index = find_patient_index(id_inp, records)
    print(f"Tìm thấy bệnh nhân: {records[index][1]}")
    print(f"Chẩn đoán hiện tại: {records[index][-1]}")
    new_sick = input("Nhập chẩn đoán mới: ").strip().title().replace("-"," ")
    records[index][-1] = new_sick
    print("Cập nhật chẩn đoán thành công!")

'''
*** Chức năng 4: Báo cáo phân loại theo độ tuổi

Yêu cầu: Viết hàm generate_age_report(records). Duyệt qua danh sách, lấy ra Năm sinh và tính Tuổi (Tuổi = Năm hiện tại - Năm sinh).

Phân loại:

Trẻ em: Tuổi < 16
Trưởng thành: 16 <= Tuổi <= 60
Người cao tuổi: Tuổi > 60
In ra số lượng bệnh nhân của từng nhóm.
'''
def generate_age_report(records):
    count_child = 0
    count_adult = 0
    count_grand = 0
    for patient in records:
        if 2026 - int(patient[2]) < 16:
            count_child +=1
        elif 2026 - int(patient[2]) <= 60:
            count_adult +=1
        else:
            count_grand += 1
            
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {count_child} bệnh nhân")
    print(f"Trưởng thành: {count_adult} bệnh nhân")
    print(f"Người cao tuổi: {count_grand} bệnh nhân")
    print('--------------------------------------')

def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5): """)
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Hãy nhập số nguyên 1-5")
            continue
    
        match choice:
            case 1:
                display_records(patient_records)
                
            case 2:
                add_patient(patient_records)
                
            case 3:
                update_diagnosis(patient_records)
                
            case 4:
                generate_age_report(patient_records)
                
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
                
                    
        
        
        
        
main()