raw_logs = []
processed_logs = []

def clean_logs(log_input):
    global raw_logs
    chars_to_remove = "!@#$"
    table = str.maketrans("", "", chars_to_remove)
    cleaned_string = log_input.translate(table)
    raw_logs = [log.strip() for log in cleaned_string.split(';') if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log.")

def filter_critical_logs():
    global raw_logs, processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    processed_logs = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def mask_ip_addresses():
    global processed_logs
    if not processed_logs:
        print(" Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    print("--- BÁO CÁO LOG AN TOÀN ---")
    for i, log in enumerate(processed_logs, 1):
        words = log.split()
        masked_words = []
        for word in words:
            if '.' in word:
                parts = word.split('.')
                masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                masked_words.append(masked_ip)
            else:
                masked_words.append(word)
        print(f"{i}. {' '.join(masked_words)}")

def main():
    while True:
        choice = input("""
============== SECURITY LOG ANALYZER ==============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
===================================================
Chọn chức năng (1-4): """)
        
        match choice:
            case "1":
                data = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
                clean_logs(data)
            case "2":
                filter_critical_logs()
            case "3":
                mask_ip_addresses()
            case "4":
                print("Cảm ơn đã sử dụng hệ thống. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()