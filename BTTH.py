raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    choice = input('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): ''')
    match choice:
        case "1":
            print("\nChuỗi dữ liệu gốc hiện tại:")
            print(raw_input)
        case "2":
            data = raw_input.split(";")
            full_name = data[0].strip().title()
            birth_year = data[1].strip()
            age = 2026 - int(birth_year)

            print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]")
            print(f"- Họ và tên: {full_name}")
            print(f"- Tuổi hiện tại: {age} tuổi")
        case "3":
            data = raw_input.split(";")
            full_name = data[0].strip().title()
            birth_year = data[1].strip()
            name_parts = full_name.split()

            ho = name_parts[0]
            ten_dem = name_parts[1]
            ten = name_parts[2]
            email = (ho[0] + ten_dem[0] + ten).lower() + "@company.com"
            member_id = ten.upper() + birth_year[-2:]

            print("\n========= THẺ THÀNH VIÊN MỚI =========")
            print(f"{'Họ và tên':<15}: {full_name}")
            print(f"{'Mã ID':<15}: {member_id}")
            print(f"{'Email':<15}: {email}")
            print("======================================")
        case "4":
            print("\nChương trình đã dừng!")
            break
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")