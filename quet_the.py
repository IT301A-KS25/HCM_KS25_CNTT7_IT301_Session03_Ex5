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

    text = text.strip()
    message_error = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    if len(text) != 5 or text[2] != ":":
        raise ValueError(message_error)
    
    hour_text = text[:2]
    minute_text = text[3:]

    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError(message_error)

    hour = int(hour_text)
    minute = int(minute_text)
    
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError(message_error)
    
    return hour * 60 + minute


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    result = []
    if k <= 0:
        return result
    
    start = len(logs) - k

    if start < 0:
        start = 0

    for i in range(len(logs) - 1, start - 1, -1):
        result.append(logs[i])
    return result


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    card = card.strip().upper()

    if len(card) != 6 or card[:2] != "VT":
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    if not card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if len(logs) > 0:
        previous_minute = logs[-1][1]
        if minute < previous_minute:
            previous_time = to_text(previous_minute)
            raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})")

    new_log = [card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    count = 0
    card = card.strip().upper()

    for log in logs:
        if log[0].upper() == card:
            count += 1
    return count


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if len(logs) == 0:
        return None, 0

    counts = [0] * 24
    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    busiest = 0
    for hour in range(1, 24):
        if counts[hour] > counts[busiest]:
            busiest = hour
    return busiest, counts[busiest]


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    results = []

    for n in sizes:
        logs = make_big_logs(n)
        count_time = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number)
        busiest_time = timeit.timeit(lambda: busiest_hour(logs), number=number)

        count_ms = count_time * 1000 / number
        busiest_ms = busiest_time * 1000 / number
        
        results.append((n, count_ms, busiest_ms))
    return results