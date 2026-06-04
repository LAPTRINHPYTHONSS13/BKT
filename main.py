
id = 101
employees = []
while True:

    print("-"*50)
    print(f"QUẢN LÝ NHÂN SỰ - STAFF MANAGER")
    print("-"*50)
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thống")
    print("4. Thoát chương trình")
    input_choice = input("Nhập lựa chọn của bạn(1 - 5): ")
    match input_choice:
        case "1":
            name = input("Nhập vào tên nhân viên: ")
            salary = input("Nhập vào mức lương: ")
            if not name.strip():
                print("Tên nhân viên không được để trống, Vui lòng nhập lại!!")
                continue
            elif not salary.strip():
                print("Lương không được để trống, vui lòng nhập lại!!!")
                continue
            elif int(salary) <= 0:
                print("Lương phải lớn hơn 0, vui lòng nhập lại!!!")
                continue
            else:
                employees_new = {
                    "id": id,
                    "name": name,
                    "salary": salary
                }
                employees.append(employees_new)
                print(f"Thêm nhân viên thành công! ID:{[id]}")
                id += 1
        
        case "2":
            print("--- DANH SÁCH NHÂN VIÊN ---")
            header = f"{"id":<10} | {"Tên nhân viên":<30} | {"Mức lương":<20}"
            print(header)
            for item in employees:
                print(f"{item["id"]:<10} | {item["name"]:<30} | {item["salary"]:<20}")

        case "3":
            del_id = input("Nhập vào id nhân viên muốn xóa: ")
            print(del_id)
            print(type(del_id))
            for item in employees:
                if str(item["id"]) == del_id:
                    employees.remove(item)
                    print("Đã xóa thành công!!")
                    break
            else:
                print("Không tìm thấy ID nhân viên!!!")
        case "4":
            print("Thoát chương trình thành công!!!")
            break
        case _:
            print("Lỗi cú pháp. Vui lòng nhập lại!")
