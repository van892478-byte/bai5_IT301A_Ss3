import timeit

DU_LIEU_MAU = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    return [luot[:] for luot in DU_LIEU_MAU]


def make_big_logs(n):
    return [[f"VT{1000 + chi_so % 500}", chi_so * 1440 // n] for chi_so in range(n)]


def to_text(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    chuoi = text.strip()
    if not (len(chuoi) == 5 and chuoi[2] == ":" and chuoi[:2].isdigit() and chuoi[3:].isdigit()):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    gio = int(chuoi[:2])
    phut = int(chuoi[3:])
    if gio > 23 or phut > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return gio * 60 + phut


def latest(logs, k):
    if k <= 0:
        return []
    ket_qua = []
    chi_so = len(logs) - 1
    dem = 0
    while chi_so >= 0 and dem < k:
        ket_qua.append(logs[chi_so])
        chi_so -= 1
        dem += 1
    return ket_qua


def add_swipe(logs, card, time_text):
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
    ma_can_dem = card.strip().upper()
    dem = 0
    chi_so = 0
    while chi_so < len(logs):
        if logs[chi_so][0].upper() == ma_can_dem:
            dem += 1
        chi_so += 1
    return dem


def busiest_hour(logs):
    if not logs:
        return None, 0

    dem_gio = [0] * 24
    chi_so = 0
    while chi_so < len(logs):
        dem_gio[logs[chi_so][1] // 60] += 1
        chi_so += 1

    gio_dong_nhat = 0
    so_luot_max = dem_gio[0]
    gio = 1
    while gio < 24:
        if dem_gio[gio] > so_luot_max:
            so_luot_max = dem_gio[gio]
            gio_dong_nhat = gio
        gio += 1

    return gio_dong_nhat, so_luot_max


def benchmark(sizes, number=10):
    ket_qua = []
    chi_so = 0
    while chi_so < len(sizes):
        kich_co = sizes[chi_so]
        nhat_ky = make_big_logs(kich_co)
        tg_1 = timeit.timeit(lambda: count_card(nhat_ky, "VT1000"), number=number) * 1000 / number
        tg_2 = timeit.timeit(lambda: busiest_hour(nhat_ky), number=number) * 1000 / number
        ket_qua.append((kich_co, tg_1, tg_2))
        chi_so += 1
    return ket_qua
