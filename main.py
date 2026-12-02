"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)
    value = int(text)
    if value < low or value > high:
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                principal = parse_money(input("Tiền gửi (đồng): "))
                rate_bp = parse_rate(input("Lãi suất (%/năm): "))
            except ValueError as error:
                principal = None
                rate_bp = None
                print(f"Lỗi: {error}")
            else:
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")

        elif choice == "2":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    months = read_count(
                        "Số tháng: ",
                        1,
                        600,
                        "Số tháng phải là số nguyên từ 1 đến 600",
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Sau {months} tháng: {money(balance_after(principal, rate_bp, months))}")

        elif choice == "3":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    target = parse_money(input("Số tiền mục tiêu (đồng): "))
                    months = months_to_reach(principal, rate_bp, target)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(f"Cần {months} tháng để đạt {money(target)}.")

        elif choice == "4":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    years = read_count(
                        "Số năm: ",
                        1,
                        50,
                        "Số năm phải là số nguyên từ 1 đến 50",
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    table = yearly_table(principal, rate_bp, years)
                    for index, balance in enumerate(table, start=1):
                        print(f"Năm {index}: {money(balance)}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            return

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
