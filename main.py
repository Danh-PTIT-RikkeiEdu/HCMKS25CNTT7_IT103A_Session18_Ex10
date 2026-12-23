"""Chương trình menu dòng lệnh xếp hạng cửa hàng Thế Giới Di Động. Chạy: python main.py"""
from xep_hang_cua_hang import ALLOWED, Report, make_stores, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THẾ GIỚI DI ĐỘNG - XẾP HẠNG CỬA HÀNG =====")
    print("1. Xếp hạng theo tiêu chí")
    print("2. Xem k cửa hàng dẫn đầu")
    print("3. Cập nhật số liệu cửa hàng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TG02 | TP.HCM | 1250 triệu | 520 đơn | 4.4 điểm"."""
    for k, (code, province, revenue, orders, score) in enumerate(rows, 1):
        print("%d. %s | %s | %d triệu | %d đơn | %.1f điểm" % (k, code, province, revenue, orders, score))


def main():
    """Vòng lặp menu, dùng Report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    stores = make_stores()
    report = Report(stores)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print("Tiêu chí:", ", ".join(ALLOWED))
                crit = input("Nhập tiêu chí, cách nhau bằng dấu phẩy: ")
                try:
                    rows = report.rank(crit)
                    show_rows(rows)
                except ValueError as e:
                    print("Lỗi:", e)
            case "2":
                crit = input("Nhập tiêu chí, cách nhau bằng dấu phẩy: ")
                k_text = input("Số cửa hàng: ")
                try:
                    rows = report.top(crit, k_text)
                    show_rows(rows)
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                code = input("Mã cửa hàng: ")
                rev = input("Doanh thu mới (triệu đồng): ")
                orders = input("Số đơn mới: ")
                try:
                    updated_code = report.update(code, rev, orders)
                    print("Đã cập nhật " + updated_code)
                except ValueError as e:
                    print("Lỗi:", e)
            case "4":
                rows = benchmark()
                print("n | bản cũ (ms) | bản mới (ms)")
                for i in range(len(rows)):
                    r = rows[i]
                    print(r[0], "|", r[1], "|", r[2])
            case "5":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
