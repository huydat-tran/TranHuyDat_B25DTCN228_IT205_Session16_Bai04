# 1. Cấu trúc lưu trữ :
#    - Lưu bằng List chứa các String. 
#    - Format gộp: "Mã-Tên-NămSinh-Bệnh". Ngăn cách nhau bởi dấu gạch ngang (-).

# 2. Thiết kế các hàm:
#    - find_patient_index: Hàm phụ trợ (dùng chung). Quét danh sách tìm ID, nhả ra vị trí index. Không thấy thì nhả -1.
   
#    - display_records (CN 1): Đập vỡ chuỗi (split) để lấy data, căn lề và in ra màn hình.
   
#    - add_patient (CN 2): Cho nhập 4 thông tin kèm vòng lặp bắt bẫy lỗi (trống, trùng mã, sai năm sinh). Tự động thay dấu '-' người dùng nhập thành khoảng trắng để bảo vệ data gốc. Cuối cùng nối chuỗi (join) và append vào List.
   
#    - update_diagnosis (CN 3): Dùng index moi chuỗi cũ ra -> cắt chuỗi -> thay chẩn đoán mới -> nối lại -> ghi đè vào vị trí cũ.
   
#    - generate_age_report (CN 4): Dùng List Comprehension rút toàn bộ năm sinh ra tính tuổi. Lọc vào 3 nhóm (<16, 16-60, >60) rồi đếm số lượng.

#    - main: Vòng lặp Menu tổng. Lấy input người dùng và điều hướng bằng match-case

import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records: list, patient_id: str):
    """Tìm id của bệnh nhân

    Args:
        records (list): Danh sách hồ sơ
        patient_id (str): ID của bệnh nhân truyền vòa

    Returns:
        int: trả về vị trí index nếu tìm thấy còn không tìm thấy thì trả về -1 
    """
    search_patient = f"{patient_id}-"

    return next((i for i, record in enumerate(records) if record.startswith(search_patient)),-1)

def display_records(records:list):
    """In ra danh sách hồ sơ

    Args:
        records (list): Danh sách hồ sơ
    """
    if not records:
        print("Hệ thống chưa có hồ sơ nào")
        return
    
    print("\n--- DANH SÁCH BỆNH NHÂN " + "-"*50)

    formatted = [
        f"{i}. [{p[0]: <5}] {p[1]:<20} | Năm sinh: {p[2]:<5} | Chuẩn đoán: {p[3]}"
        for i, p in enumerate((rec.split("-") for rec in records),start=1)
    ]

    print("\n".join(formatted))
    
def add_patient(records:list):
    """Thêm hồ sơ mới

    Args:
        records (list): Danh sách hồ sơ 
    """
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    while True:
        patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
        
        if not patient_id:
            print("Mã bệnh nhân không được để trống")
            continue
        if find_patient_index(records, patient_id) != -1:
            print("Mã bệnh nhân đã tồn tại")
            return
        break

    while True:
        patient_name = input("Nhập tên bệnh nhân: ").strip()

        if not patient_name:
            print("Tên bệnh nhân không được để trống")
            continue
        patient_name = patient_name.replace("-"," ").title()
        break
    
    current_year = datetime.datetime.now().year
    while True:
        try:
            year = int(input("Nhập năm sinh: "))

            if year < 1900 or year > current_year:
                print("Năm sinh không hợp lệ, vui lòng nhập lại")
                continue
            break
        except ValueError:
            print("Dữ liệu không hợp lệ")
            continue
    
    while True:
        diagnosis = input("Nhập chuẩn đoán bệnh: ").strip()

        if not diagnosis:
            print("Chuẩn đoán bệnh không được để trống")
            continue
        diagnosis = diagnosis.replace("-"," ").capitalize()
        break

    new_record = f"{patient_id}-{patient_name}-{year}-{diagnosis}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu là:\n{new_record}")

def update_diagnosis(records: list):
    """Update chuẩn đoán bệnh nhân

    Args:
        records (list): danh sách hồ sơ
    """
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập vào mã bệnh nhân: ").strip().upper()

    if not patient_id:
        print("Không tìm thấy mã bệnh nhân")
        return
    
    index = find_patient_index(records,patient_id)

    if index == -1:
        print("Không tìm thấy mã bệnh nhân")
        return
    
    old_record = records[index]
    parts = old_record.split("-")

    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")

    while True:
        new_diagnosis = input("Nhập chuẩn đoán mới: ").strip()

        if not new_diagnosis:
            print("Chuẩn đoán không được để trống")
            continue
        
        new_diagnosis = new_diagnosis.replace('-',' ')
        break

    parts[3] = new_diagnosis
    update_records = "-".join(parts)

    records[index] = update_records

    print("\nCập nhật chẩn đoán thành công!")
    print(f"Dữ liệu mới được lưu:\n{updated_records}")

def generate_age_report(records: list):
    """Báo cáo theo độ tuổi

    Args:
        records (list): Danh sách hồ sơ
    """
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.datetime.now().year

    ages = [current_year - int(rec.split("-")[2]) for rec in records]

    child = len([age for age in ages if age < 16])
    adult = len([age for age in ages if 16 <= age <= 60])
    senior = len([age for age in ages if age > 60])
            
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {senior} bệnh nhân")
    print("-" * 38)

def main():
    while True:
        choice = input("""===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5): """)

        match choice:
            case '1':
                display_records(patient_records)
            
            case '2':
                add_patient(patient_records)
            
            case '3':
                update_diagnosis(patient_records)
            
            case '4':
                generate_age_report(patient_records)

            case '5':
                print("Đang thoát chương trình")
                break
            case _:
                print("Sai lựa chọn yêu cầu chọn lại")

main()