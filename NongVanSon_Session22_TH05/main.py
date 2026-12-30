"""Chương trình menu dòng lệnh sao kê BIDV. Chạy: python main.py"""
from sao_ke import Statement, make_rows, money, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BIDV - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê")
    print("2. Thêm giao dịch")
    print("3. Tra giao dịch theo khoảng ngày")
    print("4. Đo so sánh hai cách tra")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "2026-12-01 | GD0001 | 15.000.000đ | Nhận lương"."""
    for date, code, amount, note in rows:
        print("%s | %s | %s | %s" % (date, code, money(amount), note))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    statement = Statement(make_rows())
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(statement.rows)
            elif choice == "2":
                date = input("Ngày (YYYY-MM-DD): ")
                amount = input("Số tiền (âm là tiền ra): ")
                note = input("Nội dung: ")
                code, position = statement.add(date, amount, note)
                print(f"Đã thêm {code} ở vị trí {position}")
            elif choice == "3":
                start = input("Từ ngày (YYYY-MM-DD): ")
                end = input("Đến ngày (YYYY-MM-DD): ")
                # Kiểm tra ngày trước rồi mới in kết quả.
                rows = statement.period(start, end)
                count, money_in, money_out = statement.summary(start, end)
                show_rows(rows)
                print(f"Có {count} giao dịch | tiền vào {money(money_in)} | tiền ra {money(money_out)}")
            elif choice == "4":
                print("n | duyệt cả sổ (ms) | bisect (ms)")
                for n, scan_ms, bisect_ms in benchmark():
                    print(f"{n} | {scan_ms:.2f} | {bisect_ms:.2f}")
            elif choice == "5":
                print(f"Sổ có {len(statement.rows)} giao dịch. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
