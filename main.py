from check_in import (make_passengers, format_passenger, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, BAGGAGE_LIMIT)


def show_menu():
    print("\n===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    i = 1
    for p in passengers:
        print(f"{i}. {format_passenger(p)}")
        i += 1


def view_menu(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub = input("Chọn cách xem: ").strip()
    if sub == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif sub in ("2", "3"):
        try:
            k = parse_count(input("Số hành khách: "))
            if sub == "2":
                print_list(first_k(passengers, k))
            else:
                print_list(last_k(passengers, k))
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý (kg): ")
    try:
        pos = check_in(passengers, code, name, kg_text)
        print(f"Đã check-in {code.strip().upper()} ở vị trí {pos}/{len(passengers)}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def find_menu(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    sub = input("Chọn cách tìm: ").strip()
    if sub not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    code = input("Mã đặt chỗ: ").strip().upper()
    if sub == "1":
        p, steps = find_linear(passengers, code)
        label = "Tìm tuần tự"
    else:
        p, steps = find_early_stop(passengers, code)
        label = "Tìm có dừng sớm"
    if p is not None:
        print(f"{label}: {format_passenger(p)} (so sánh {steps} mã).")
    else:
        print(f"{label}: không có {code} (so sánh {steps} mã).")


def main():
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(passengers)
        elif choice == "2":
            checkin_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            total_kg, over = baggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {over} hành khách.")
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
