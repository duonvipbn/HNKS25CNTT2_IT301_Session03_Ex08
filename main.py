"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if not vouchers:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for index, voucher in enumerate(vouchers, start=1):
            print(f"{index}. {voucher[0]} | {voucher[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        count_text = input("Số voucher: ")
        try:
            count = _parse_positive(count_text, "Số voucher phải là số nguyên dương")
            for voucher in reversed(vouchers[-count:]):
                print(f"{voucher[0]} | {voucher[1]}k")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
        return
    formatted = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
    print(f"Mã trùng: {formatted}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_first = None
    previous_second = None
    for size, first_ms, second_ms in rows:
        first_text = f"{first_ms:.1f}"
        second_text = f"{second_ms:.1f}"
        if previous_first is not None and previous_first > 0:
            first_text += f" (x{first_ms / previous_first:.1f})"
        if previous_second is not None and previous_second > 0:
            second_text += f" (x{second_ms / previous_second:.1f})"
        print(f"{size} | {first_text} | {second_text}")
        previous_first = first_ms
        previous_second = second_ms


def _parse_positive(text, message):
    """Đổi dữ liệu người dùng nhập thành số nguyên dương."""
    normalized = text.strip()
    if not normalized.isdecimal() or int(normalized) <= 0:
        raise ValueError(message)
    return int(normalized)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            return

        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code = input("Mã voucher: ")
            value = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code, value)
                print(
                    f"Đã phát {voucher[0]} trị giá {voucher[1]}k. "
                    f"Lô có {len(vouchers)} voucher."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
