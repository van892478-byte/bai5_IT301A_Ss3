from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

DS_CO = (20000, 40000, 80000)


def show_menu():
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    so_nhap = input("Số lượt cần xem: ").strip()
    if not so_nhap.isdigit() or int(so_nhap) <= 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    so_luot = int(so_nhap)
    ds_luot = latest(logs, so_luot)
    chi_so = 0
    while chi_so < len(ds_luot):
        luot = ds_luot[chi_so]
        print(f"{chi_so + 1}. {to_text(luot[1])} | {luot[0]}")
        chi_so += 1


def add_menu(logs):
    ma_nhap = input("Mã thẻ: ")
    gio_nhap = input("Giờ quẹt (HH:MM): ")
    try:
        luot_moi = add_swipe(logs, ma_nhap, gio_nhap)
        print(f"Đã ghi lượt {luot_moi[0]} lúc {to_text(luot_moi[1])}. Tổng {len(logs)} lượt.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    lua_chon = input("Chọn tra cứu: ").strip()

    match lua_chon:
        case "1":
            ma_nhap = input("Mã thẻ: ")
            ma_chuan = ma_nhap.strip().upper()
            so_luot = count_card(logs, ma_chuan)
            print(f"Thẻ {ma_chuan} quẹt {so_luot} lượt.")
        case "2":
            gio, so_luot = busiest_hour(logs)
            if gio is None:
                print("Nhật ký đang trống.")
            else:
                print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    ds_ket_qua = benchmark(DS_CO)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    tg1_truoc = None
    tg2_truoc = None
    chi_so = 0
    while chi_so < len(ds_ket_qua):
        kich_co, tg_1, tg_2 = ds_ket_qua[chi_so]
        if tg1_truoc is None:
            cot_1 = f"{tg_1:.2f}"
            cot_2 = f"{tg_2:.2f}"
        else:
            ti_le_1 = tg_1 / tg1_truoc if tg1_truoc > 0 else 0.0
            ti_le_2 = tg_2 / tg2_truoc if tg2_truoc > 0 else 0.0
            cot_1 = f"{tg_1:.2f} (x{ti_le_1:.1f})"
            cot_2 = f"{tg_2:.2f} (x{ti_le_2:.1f})"
        print(f"{kich_co} | {cot_1} | {cot_2}")
        tg1_truoc = tg_1
        tg2_truoc = tg_2
        chi_so += 1


def main():
    nhat_ky = make_logs()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                latest_menu(nhat_ky)
            case "2":
                add_menu(nhat_ky)
            case "3":
                search_menu(nhat_ky)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã lưu nhật ký. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
