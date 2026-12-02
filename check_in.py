SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    code = text.strip().upper()
    if len(code) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    if not ("A" <= code[0] <= "Z" and "A" <= code[1] <= "Z"):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    for ch in code[2:]:
        if not ("0" <= ch <= "9"):
            raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return int(text)


def first_k(passengers, k):
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    if k <= 0:
        return []
    return passengers[-k:]


def find_linear(passengers, code):
    target = code.strip().upper()
    steps = 0
    for p in passengers:
        steps += 1
        if p[0] == target:
            return p, steps
    return None, steps


def find_early_stop(passengers, code):
    target = code.strip().upper()
    steps = 0
    for p in passengers:
        steps += 1
        if p[0] == target:
            return p, steps
        if p[0] > target:
            return None, steps
    return None, steps


def check_in(passengers, code_text, name, kg_text):
    code = normalize_code(code_text)
    for p in passengers:
        if p[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
    name = name.strip()
    if not name:
        raise ValueError("Họ tên không được để trống")
    kg_str = str(kg_text).strip()
    if not kg_str.isdigit():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    kg = int(kg_str)
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    pos = 0
    while pos < len(passengers) and passengers[pos][0] < code:
        pos += 1
    passengers.insert(pos, [code, name, kg])
    return pos + 1


def baggage_stats(passengers):
    total_kg = 0
    over = 0
    for p in passengers:
        total_kg += p[2]
        if p[2] > BAGGAGE_LIMIT:
            over += 1
    return total_kg, over
