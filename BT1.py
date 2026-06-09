raw_logs = []
processed_logs = []
def clean_raw_logs(input_string: str,raw_logs):
    trash_chars = "!@#$"
    mapping_table = str.maketrans("", "", trash_chars)
    cleaned_string = input_string.translate(mapping_table)
    for log in cleaned_string:
        if log.strip(";"):
            raw_logs.append(log.strip())
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")
def filter_warning_logs(raw_logs,processed_logs):
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    processed_logs = [
        log for log in raw_logs 
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")
def mask_ip_addresses(processed_logs) -> list:
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []
    masked_report = []
    for log in processed_logs:
        words = log.split()
        masked_words = []
        for word in words:
            if "." in word and any(char.isdigit() for char in word):
                ip_parts = word.split(".")
                if len(ip_parts) == 4:
                    ip_parts[2] = "*"
                    ip_parts[3] = "*"
                    masked_word = ".".join(ip_parts)
                    masked_words.append(masked_word)
                else:
                    masked_words.append(word)
            else:
                masked_words.append(word)

        masked_report.append(" ".join(masked_words))

    print("Báo cáo log an toàn:")
    for index, log in enumerate(masked_report, start=1):
        print(f"{index}. {log}")
    return masked_report
def main():
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- NẠP DỮ LIỆU LOG ---")
            user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            clean_raw_logs(user_input)

        elif choice == "2":
            print("\n--- LỌC CẢNH BÁO ---")
            filter_warning_logs()

        elif choice == "3":
            print("\n--- MÃ HÓA IP ---")
            mask_ip_addresses()

        elif choice == "4":
            print("\nĐã đóng hệ thống an toàn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()