def main():
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                for i, (code, phone) in enumerate(waiting(queue), 1):
                    print(f"{i}. {code} | {phone}")

                print(f"Đang chờ: {queue.size()} cuộc gọi")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                code, phone = incoming(queue, phone)

                print(f"Đã xếp {code} ({phone}), vị trí {queue.size()}.")

            elif choice == "3":
                code, phone = answer(queue)
                print(f"Đang nghe {code} ({phone}).")

            elif choice == "4":
                if queue.is_empty():
                    print("Không có cuộc gọi đang chờ.")
                else:
                    code, phone = queue.peek()
                    print(f"Tiếp theo: {code} ({phone})")

            elif choice == "5":
                print("Tổng đài kết thúc ca trực. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")