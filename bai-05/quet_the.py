"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    chuoi = text.strip()
    if not (len(chuoi) == 5 and chuoi[2] == ":" and chuoi[:2].isdigit() and chuoi[3:].isdigit()):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    gio = int(chuoi[:2])
    phut = int(chuoi[3:])
    if gio > 23 or phut > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return gio * 60 + phut


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if k <= 0:
        return []
    return logs[-k:][::-1]


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    ma_the = card.strip().upper()
    if not (len(ma_the) == 6 and ma_the.startswith("VT") and ma_the[2:].isdigit()):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    phut = parse_time(time_text)
    if logs and phut < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")

    luot_moi = [ma_the, phut]
    logs.append(luot_moi)
    return luot_moi


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    ma_can_dem = card.strip().upper()
    dem = 0
    for luot in logs:
        if luot[0].upper() == ma_can_dem:
            dem += 1
    return dem


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return None, 0

    dem_gio = [0] * 24
    for luot in logs:
        dem_gio[luot[1] // 60] += 1

    gio_dong_nhat = 0
    so_luot_max = dem_gio[0]
    for gio in range(1, 24):
        if dem_gio[gio] > so_luot_max:
            so_luot_max = dem_gio[gio]
            gio_dong_nhat = gio

    return gio_dong_nhat, so_luot_max


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    ket_qua = []
    for n in sizes:
        nhat_ky = make_big_logs(n)
        tg_1 = timeit.timeit(lambda: count_card(nhat_ky, "VT1000"), number=number) * 1000 / number
        tg_2 = timeit.timeit(lambda: busiest_hour(nhat_ky), number=number) * 1000 / number
        ket_qua.append((n, tg_1, tg_2))
    return ket_qua
