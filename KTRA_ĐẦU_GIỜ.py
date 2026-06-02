car = []
car_id = 1
while True :
    print('___________________ Bãi Quản Lý Xe_____________________')
    print('1. Check-in (đăng kí xe vào)')
    print('2. Báo Cáo Tồn kho (hiển thị danh sách)')
    print("3. Tìm kiếm xe theo mã (ID)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát chương trình")
    print('_______________________________________________________')

    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == '1':
        print("\n--- THÊM XE MỚI ---")
        
        car_type = ""
        while car_type == "":
            car_type = input("Nhập loại xe (ví dụ: Ô tô, Xe máy): ").strip()
            if car_type == "":
                print("Lỗi: Loại xe không được để trống! Vui lòng nhập lại.")
                
        owner = ""
        while owner == "":
            owner = input("Nhập tên chủ xe: ").strip()
            if owner == "":
                print("Lỗi: Tên chủ xe không được để trống! Vui lòng nhập lại.")
        
        xe_moi = {
            'id': car_id,
            'type': car_type,
            'owner': owner
        }
        
        car.append(xe_moi)
        print(f" Thêm xe thành công! Mã ID của xe là: {car_id}")
        car_id += 1

    elif choice == '2':
        print("\n--- DANH SÁCH XE TRONG BÃI ---")
        if len(car) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print("ID | Loại Xe | Tên Chủ Xe")
            print("------------------------")
            for xe in car:
                print(xe['id'], "|", xe['type'], "|", xe['owner'])

    elif choice == '3':
        print("\n--- TÌM KIẾM XE ---")
        if len(car) == 0:
            print("Bãi xe đang trống, không có dữ liệu để tìm kiếm!")
        else:
            search_id_str = input("Nhập ID xe cần tìm: ").strip()
            
            if search_id_str.isdigit():
                search_id = int(search_id_str)
                tim_thay = False
                
                for xe in car:
                    if xe['id'] == search_id:
                        print(" Tìm thấy thông tin xe:")
                        print(xe)
                        tim_thay = True
                        break
                
                if not tim_thay:
                    print(f"Không tìm thấy xe có ID {search_id}!")
            else:
                print("Lỗi: ID phải là một số nguyên!")

    elif choice == '4':
        print("\n--- XÓA XE KHỎI BÃI ---")
        if len(car) == 0:
            print("Bãi xe đang trống, không có xe để xóa!")
        else:
            delete_id_str = input("Nhập ID xe cần xóa: ").strip()
            
            if delete_id_str.isdigit():
                delete_id = int(delete_id_str)
                xe_can_xoa = None
                
                for xe in car:
                    if xe['id'] == delete_id:
                        xe_can_xoa = xe
                        break
                
                if xe_can_xoa is not None:
                    car.remove(xe_can_xoa)
                    print(f" Đã xóa xe ID [{delete_id}] thành công!")
                else:
                    print("Không tìm thấy xe để xóa!")
            else:
                print("Lỗi: ID phải là một số nguyên!")

    elif choice == '5':
        print("\nCảm ơn bạn đã sử dụng hệ thống Smart Parking. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")