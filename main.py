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
    try:
        k = int(input("Nhập số lượt muốn xem: "))

        if k <= 0:
            print("Lỗi: Số lượt phải là số nguyên dương")
            return

    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    result = latest(logs, k)

    for i in range(len(result)):
        card = result[i][0]
        minute = result[i][1]
        print(f"{i + 1}. {to_text(minute)} | {card}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Nhập mã thẻ: ")
    time_text = input("Nhập giờ quẹt (HH:MM): ")

    try:
        new_log = add_swipe(logs, card, time_text)
        print(
            f"Đã ghi lượt {new_log[0]} lúc "
            f"{to_text(new_log[1])}. Tổng {len(logs)} lượt."
        )
    except ValueError as error:
        print(f"Lỗi: {error}")



def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print()
    print("===== TRA CỨU =====")
    print("1. Tra cứu số lượt theo mã thẻ")
    print("2. Tìm giờ đông nhất")
    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        card = input("Nhập mã thẻ cần tra cứu: ")
        total = count_card(logs, card)
        print(f"Thẻ {card.strip().upper()} quẹt {total} lượt.")
    elif choice == "2":
        hour, total = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00 - {total} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")

def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    results = benchmark(SIZES)

    print()
    print("===== KẾT QUẢ ĐO HIỆU NĂNG =====")
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = 0
    previous_busiest = 0

    for result in results:
        n = result[0]
        count_ms = result[1]
        busiest_ms = result[2]
        print(f"{n} | {count_ms:.3f} | {busiest_ms:.3f}")
        if previous_count == 0:
            print("Tỉ lệ so với lần trước: Chưa có dữ liệu")
        else:
            count_ratio = count_ms / previous_count
            busiest_ratio = busiest_ms / previous_busiest
            print(
                f"Tỉ lệ thời gian: đếm thẻ {count_ratio:.2f} lần, "
                f"giờ đông nhất {busiest_ratio:.2f} lần"
            )

        previous_count = count_ms
        previous_busiest = busiest_ms



def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ")
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
