'''
    Phân tích & Thiết kế giải pháp
        Input
            Mã đơn hàng: string (có thể nhập thường, thừa khoảng trắng).

            Trạng thái đơn hàng: string (PENDING, DELIVERING, COMPLETED, CANCELLED).

            Lựa chọn menu: int (1–4).

            Vị trí đơn hàng: int (>=1).

        Output
            Danh sách đơn hàng hiện tại.

            Thông báo thêm/sửa/xóa thành công hoặc lỗi.

            Thống kê số lượng đơn hàng theo trạng thái.

            Thông báo thoát chương trình.

        Giải pháp
            Dùng list để lưu trữ đơn hàng, mỗi phần tử có dạng "MÃ - TRẠNG_THÁI".

            Các thao tác:

            Hiển thị: duyệt list, in ra theo số thứ tự. Nếu rỗng → báo "Danh sách trống".

            Thêm: chuẩn hóa input (strip(), upper()), ghép chuỗi "MÃ - TRẠNG_THÁI", thêm vào cuối bằng append().

            Sửa: nhập vị trí, kiểm tra hợp lệ, chuẩn hóa dữ liệu, gán lại phần tử.

            Xóa: nhập vị trí, kiểm tra hợp lệ, dùng pop().

            Thống kê: duyệt list, tách trạng thái bằng split(" - "), đếm số lượng theo từng trạng thái.

            Thoát: break.

        Edge Cases
            Nhập mã/trạng thái viết thường/thừa khoảng trắng → chuẩn hóa.

            Nhập sai vị trí khi sửa/xóa → báo lỗi.

            Nhập chữ thay vì số ở vị trí → báo lỗi.

            Nhập sai menu → báo lỗi.

            Danh sách rỗng nhưng thống kê → vẫn hiển thị số lượng 0.

        Pseudocode
            order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

            while True:
                hiển thị menu chính
                nhập choice
                match choice:
                    case "1": hiển thị danh sách
                    case "2": hiển thị menu con
                        case "1": thêm đơn hàng
                        case "2": sửa theo vị trí
                        case "3": xóa theo vị trí
                        case "4": quay lại
                    case "3": thống kê trạng thái
                    case "4": thoát
                    case _: báo lỗi

'''

# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
    ''')
    choice = input("Mời bạn chọn chức năng (1-4): ")

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list, start=1):
                    print(f"{index}. {value}")

        case "2":
            while True:
                print('''
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
                ''')
                sub_choice = input("Mời bạn chọn chức năng (1-4): ")

                match sub_choice:
                    case "1":
                        order_id = input("Nhập mã đơn hàng: ").strip().upper()
                        status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        new_order = f"{order_id} - {status}"
                        order_list.append(new_order)
                        print(f"Đã thêm đơn hàng: {new_order}")

                    case "2":
                        pos = int(input("Nhập vị trí đơn hàng cần sửa: "))

                        if pos < 1 or pos > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            order_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                            status = input("Nhập trạng thái mới: ").strip().upper()
                            order_list[pos - 1] = f"{order_id} - {status}"
                            print("Đã cập nhật thành công!")

                    case "3":
                        pos = int(input("Nhập vị trí đơn hàng cần xóa: "))

                        if pos < 1 or pos > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            deleted_order = order_list.pop(pos - 1)
                            print(f"Đã xóa đơn hàng: {deleted_order}")

                    case "4":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1]
                    if status == "PENDING":
                        pending_count += 1
                    elif status == "DELIVERING":
                        delivering_count += 1
                    elif status == "COMPLETED":
                        completed_count += 1
                    elif status == "CANCELLED":
                        cancelled_count += 1

            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending_count}")
            print(f"DELIVERING: {delivering_count}")
            print(f"COMPLETED: {completed_count}")
            print(f"CANCELLED: {cancelled_count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        case "4":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
