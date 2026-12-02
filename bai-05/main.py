"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    so_nhap = input("Số lượt cần xem: ").strip()
    if not so_nhap.isdigit() or int(so_nhap) <= 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    k = int(so_nhap)
    ds_luot = latest(logs, k)
    for stt, luot in enumerate(ds_luot, start=1):
        print(f"{stt}. {to_text(luot[1])} | {luot[0]}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma_nhap = input("Mã thẻ: ")
    gio_nhap = input("Giờ quẹt (HH:MM): ")
    try:
        luot_moi = add_swipe(logs, ma_nhap, gio_nhap)
        print(f"Đã ghi lượt {luot_moi[0]} lúc {to_text(luot_moi[1])}. Tổng {len(logs)} lượt.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    lua_chon = input("Chọn tra cứu: ").strip()

    if lua_chon == "1":
        ma_nhap = input("Mã thẻ: ")
        ma_chuan = ma_nhap.strip().upper()
        so_luot = count_card(logs, ma_chuan)
        print(f"Thẻ {ma_chuan} quẹt {so_luot} lượt.")
    elif lua_chon == "2":
        gio, so_luot = busiest_hour(logs)
        if gio is None:
            print("Nhật ký đang trống.")
        else:
            print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    ds_ket_qua = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    tg1_truoc = None
    tg2_truoc = None
    for n, tg_1, tg_2 in ds_ket_qua:
        if tg1_truoc is None:
            cot_1 = f"{tg_1:.2f}"
            cot_2 = f"{tg_2:.2f}"
        else:
            ti_le_1 = tg_1 / tg1_truoc if tg1_truoc > 0 else 0.0
            ti_le_2 = tg_2 / tg2_truoc if tg2_truoc > 0 else 0.0
            cot_1 = f"{tg_1:.2f} (x{ti_le_1:.1f})"
            cot_2 = f"{tg_2:.2f} (x{ti_le_2:.1f})"
        print(f"{n} | {cot_1} | {cot_2}")
        tg1_truoc = tg_1
        tg2_truoc = tg_2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        if lua_chon == "1":
            latest_menu(logs)
        elif lua_chon == "2":
            add_menu(logs)
        elif lua_chon == "3":
            search_menu(logs)
        elif lua_chon == "4":
            benchmark_menu()
        elif lua_chon == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
