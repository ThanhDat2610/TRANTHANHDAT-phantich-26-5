# Phan tich Input / Output

# Input:
# - choice: lua chon menu
# - sub_choice: lua chon menu con
# - order_code: ma don hang
# - order_status: trang thai don hang
# - order_position: vi tri don hang

# Output:
# - Hien thi danh sach don hang
# - Them, sua, xoa don hang
# - Thong ke so luong don hang theo trang thai
# - Thong bao loi neu du lieu khong hop le


# De xuat giai phap

# - Dung while de tao menu lap
# - Dung match case xu ly menu
# - Dung strip() de xoa khoang trang
# - Dung upper() de chuyen chu hoa
# - Dung append() de them don hang
# - Dung pop() de xoa don hang
# - Dung split(" - ") de tach ma va trang thai
# - Dung try except tranh crash khi nhap sai


# Thiet ke thuat toan

# - Tao danh sach don hang ban dau
#
# - Lap menu chinh
#
# - Neu chon 1
#     + Hien thi danh sach don hang
#
# - Neu chon 2
#     + Hien thi menu con
#     + Them / Sua / Xoa don hang
#
# - Neu chon 3
#     + Duyet danh sach
#     + Tach trang thai
#     + Dem tung loai trang thai
#
# - Neu chon 4
#     + Thoat chuong trinh
#
# - Neu nhap sai
#     + Bao loi
#     + Quay lai menu


order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:

    print("""
===== HE THONG QUAN LY DON HANG GRAB EXPRESS =====
1. Hien thi danh sach don hang
2. Cap nhat danh sach don hang
3. Thong ke don hang theo trang thai
4. Thoat chuong trinh
""")

    choice = input("Nhap lua chon cua ban: ")

    match choice:

        case "1":

            if len(order_list) == 0:
                print("Danh sach don hang hien dang trong.")

            else:

                print("\nDanh sach don hang hien tai:")

                for index, order in enumerate(order_list, 1):
                    print(f"{index}. {order}")


        case "2":

            while True:

                print("""
----- CAP NHAT DANH SACH DON HANG -----
1. Them don hang moi
2. Sua don hang theo vi tri
3. Xoa don hang theo vi tri
4. Quay lai menu chinh
""")

                sub_choice = input("Nhap lua chon cua ban: ")

                match sub_choice:

                    case "1":

                        order_code = input("Nhap ma don hang: ").strip().upper()

                        order_status = input("Nhap trang thai don hang: ").strip().upper()

                        new_order = f"{order_code} - {order_status}"

                        order_list.append(new_order)

                        print("Them don hang thanh cong!")


                    case "2":

                        try:
                            order_position = int(input("Nhap vi tri can sua: "))

                        except:
                            print("Vi tri khong hop le!")
                            continue


                        if order_position < 1 or order_position > len(order_list):

                            print("Khong ton tai don hang o vi tri nay!")

                        else:

                            order_code = input("Nhap ma moi: ").strip().upper()

                            order_status = input("Nhap trang thai moi: ").strip().upper()

                            order_list[order_position - 1] = f"{order_code} - {order_status}"

                            print("Cap nhat thanh cong!")


                    case "3":

                        try:
                            order_position = int(input("Nhap vi tri can xoa: "))

                        except:
                            print("Vi tri khong hop le!")
                            continue


                        if order_position < 1 or order_position > len(order_list):

                            print("Khong ton tai don hang o vi tri nay!")

                        else:

                            deleted_order = order_list.pop(order_position - 1)

                            print(f"Da xoa: {deleted_order}")


                    case "4":
                        break


                    case _:
                        print("Lua chon khong hop le, vui long nhap lai!")


        case "3":

            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0


            for order in order_list:

                order_info = order.split(" - ")

                status = order_info[1]


                if status == "PENDING":
                    pending_count += 1

                elif status == "DELIVERING":
                    delivering_count += 1

                elif status == "COMPLETED":
                    completed_count += 1

                elif status == "CANCELLED":
                    cancelled_count += 1


            print("\n===== THONG KE DON HANG =====")

            print(f"PENDING: {pending_count}")

            print(f"DELIVERING: {delivering_count}")

            print(f"COMPLETED: {completed_count}")

            print(f"CANCELLED: {cancelled_count}")

            print(f"Tong so don hang: {len(order_list)}")


        case "4":

            print("Thoat chuong trinh")

            break


        case _:

            print("Lua chon khong hop le, vui long nhap lai!")