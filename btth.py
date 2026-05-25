raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    decision = int(input("==== HỆ THỐNG XỬ LÝ THÀNH VIÊN ====\n"
                         "1. Hiển thị chuỗi dữ liệu gốc\n"
                         "2. Chuẩn hóa họ tên và tính tuổi\n"
                         "3. Tạo mã id và email tự động\n"
                         "4. Thoát chương trình\n"
                         "===================================\n"
                         "Lựa chọn của bạn: "
                         ))
    match decision:
        case 1:
            print(f"Dữ liệu gốc: {raw_input}")
        case 2:
            part = raw_input.strip().split(";")
            name = part[0].title()
            birth_year = int(part[1])
            age = 2026 - birth_year
            print("Dữ liệu đã được chuẩn hóa")
            print(f"Họ và tên: {name}")
            print(f"Tuổi hiện tại: {age}")
        case 3:
            part = raw_input.strip().split(";")
            first_char = part[0][0]
            second_char = part[0][7]
            third_char = part[0][11:13:1]
            name_email = first_char+second_char+third_char.lower()
            full_email = name_email+"@comapy.com"
            name = part[0].title()
            ppl_id = third_char.upper() + part[1][4:7:1]
            print("============================\n"
                  "     THẺ THÀNH VIÊN MỚI      \n"
                  "============================\n"
                  f"Họ và tên:  {name}\n"
                  f"Mã Id:  {ppl_id}\n"
                  f"Email:  {full_email}\n"
                  "============================\n"
                  )

        case 4:
            print("Cảm ơn đã sử dụng!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
