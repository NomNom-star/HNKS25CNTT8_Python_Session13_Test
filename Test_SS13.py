employees = []

start_id = 101
while True:
    print("==========================================")
    print("QUẢN LÝ NHÂN SỰ - STAFF MANAGER")
    print("==========================================")
    print("1. Thêm nhân viên mới")
    print("2. Hiển thị danh sách nhân viên")
    print("3. Xóa nhân viên")
    print("4. Thoát chương trình")
    
    choice = input("Vui lòng chọn một tùy chọn (1-4): ")
    
    if choice == '1':
        new_name = input("Nhập tên nhân viên: ")
        
        if new_name.strip() == "":
            print("\nTên nhân viên không được để trống. Vui lòng thử lại.")
            continue
        
        new_salary = input("\nNhập mức lương nhân viên: ")
        if new_salary.strip() == "" or float(new_salary) <= 0:
            print("\nMức lương không được để trống và phải là một số dương. Vui lòng thử lại.")
            continue

        employee_id = start_id
        
        employees.append({'id': employee_id, 'name': new_name, 'salary': float(new_salary)})
       
        print(f"Đã thêm nhân viên với ID: {employee_id}")
        start_id += 1
    
    elif choice == '2':
        if not employees:
            print("\nDanh sách nhân viên trống.")
            continue
        else:
            print("Danh sách nhân viên:")
            print("ID      | Tên             | Lương")
            for emp in employees:
                print(f"{emp['id']}    | {emp['name']}        | {emp['salary']}")
                
    elif choice == '3':
        if not employees:
            print("\nDanh sách nhân viên trống. Không có nhân viên nào để xóa.")
            continue
                
        delete_id = int(input("Nhập ID cần xóa: "))

        for emp in employees:
            if emp["id"] == delete_id:
                employees.remove(emp)
                print(f"Xóa thành công nhân viên với ID: {delete_id}!")
                continue
            else:
                print("Không tìm thấy nhân viên để xóa.")
                
    elif choice == '4':
        print("\nThoát chương trình!")
        break
    
    else :
        print("\nVui lòng nhập số 1-4")
        break
                    
                
