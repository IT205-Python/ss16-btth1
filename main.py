raw_logs = []
processed_logs = []

def make_trans_log(log_input):
    translation_table = str.maketrans("", "", "!@#$")
    cleaned_text = log_input.translate(translation_table)
    logs = [log.strip() for log in cleaned_text.split(";") if log.strip()]
    return logs

def load_logs():
    global raw_logs
    print("NẠP DỮ LIỆU LOG".center(30, "-"))
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    raw_logs = make_trans_log(log_input)
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_warning_logs():
    global processed_logs

    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    print("LỌC CẢNH BÁO".center(20, "-"))

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")
        
def mask_ip_logs():
    global processed_logs

    if len(raw_logs) == 0:
        print("Chưa có dữ liệu log")
        return

    processed_logs = []

    for log in raw_logs:
        words = log.split()

        for i in range(len(words)):
            parts = words[i].split(".")

            if len(parts) == 4 and all(part.isdigit() for part in parts):
                words[i] = f"{parts[0]}.{parts[1]}.xxx.xxx"

        processed_logs.append(" ".join(words))

    print("Đã mã hóa IP thành công.")

def main():
    while True:
        print("SECURITY LOG ANALYZER".center(60, "="))
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=" * 60)

        try:
            choice = int(input("Hãy nhập lựa chọn của bạn (1-4): "))
        except ValueError:
            print("Bạn phải nhập lựa chọn là số!!")
            continue

        match choice:
            case 1:
                load_logs()
            case 2:
                filter_warning_logs()
            case 3:
                mask_ip_logs()
            case 4:
                print("It say goodbye!!")
                break
            case _:
                print("Lựa chọn của bạn không hợp lệ!!!")

if __name__ == "__main__":
    main()