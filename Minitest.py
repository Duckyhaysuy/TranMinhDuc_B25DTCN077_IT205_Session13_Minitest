staff_list = [
    {'id': 101,
     'name': "Nguyen Van A",
     'salary': 10.0
     },

    {'id': 102,
     'name': "Le Thi B",
     'salary': 15.5
     },

]
next_id = 103

while True:
    print("""
        Quản lý nhân sự - STAFF MANAGER
        1. Thêm nhân viên mới
        2. Danh sách nhân viên4
        3. Tìm kiếm nhân viên (theo mã)
        4. Xóa nhân viên
        5. Thoát chương trình
""")
    choice = input("Nhập lựa chọn: ").strip()
    if choice == "1":

        while True:
            name = input("Nhập tên nhân viên: ").strip()
            if name == "":
                print("Tên không được để trống!")
            else:
                break

        while True:
            salary = input("Nhập lương: ").strip()
            if salary == "":
                print("Lương không được để trống!")
                continue
            try:
                salary = float(salary)
                if salary <= 0:
                    print("Lương phải lớn hơn 0!")
                else:
                    break
            except:
                print("Lương phải là số!")

        new_staff = {
            "id": next_id,
            "name": name,
            "salary": salary
        }

        staff_list.append(new_staff)

        print(f"Thêm nhân viên thành công! ID: {next_id}")

        next_id += 1

    elif choice == "2":

        if len(staff_list) == 0:
            print("Chưa có dữ liệu nhân sự!")

        else:
            print("\n{:<10}{:<25}{:<15}".format("ID", "NAME", "SALARY"))

            for staff in staff_list:
                print("{:<10}{:<25}{:<15}".format(
                    staff["id"],
                    staff["name"],
                    staff["salary"]
                ))

    elif choice == "3":
        find_id = input("Nhập ID cần tìm: ").strip()

        if find_id.isdigit():
            find_id = int(find_id)
            found = False
            for staff in staff_list:
                if staff["id"] == find_id:
                    print(staff)
                    found = True
                    break
            if found == False:
                print(f"Không tìm thấy nhân viên có ID {find_id}!")

        else:
            print("ID phải là số!")

    elif choice == "4":
        delete_id = input("Nhập ID cần xóa: ").strip()
        if delete_id.isdigit():
            delete_id = int(delete_id)
            found = False
            for staff in staff_list:

                if staff["id"] == delete_id:
                    staff_list.remove(staff)
                    print(f"Đã xóa nhân viên ID {delete_id} thành công!")
                    found = True
                    break

            if found == False:
                print("Không tìm thấy nhân viên để xóa!")
        else:
            print("ID phải là số!")

    elif choice == "5":
        print("Thoát chương trình!")
        break
    else:
        print("Lựa chọn không hợp lệ!")