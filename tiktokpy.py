
import os
import zipfile
import shutil

def extract_main_binary(ipa_path, output_dir="extracted_ipa"):
    if not os.path.exists(ipa_path):
        print(f"[-] Không tìm thấy file IPA: {ipa_path}")
        return
    
    print(f"[+] Đang tiến hành giải nén {ipa_path}...")
    os.makedirs(output_dir, exist_ok=True)
    
    with zipfile.ZipFile(ipa_path, 'r') as zip_ref:
        zip_ref.extractall(output_dir)
        
    payload_dir = os.path.join(output_dir, "Payload")
    if not os.path.exists(payload_dir):
        print("[-] Cấu trúc IPA không hợp lệ (không tìm thấy thư mục Payload).")
        return
        
    app_folders = [f for f in os.listdir(payload_dir) if f.endswith(".app")]
    if not app_folders:
        print("[-] Không tìm thấy thư mục .app bên trong Payload.")
        return
        
    app_name = app_folders[0]
    app_path = os.path.join(payload_dir, app_name)
    print(f"[+] Đã định vị ứng dụng: {app_name}")
    
    target_bin_dir = os.path.join(output_dir, "filtered_binary")
    os.makedirs(target_bin_dir, exist_ok=True)
    
    # Tên file binary chính thường trùng với tên app (bỏ đuôi .app)
    executable_name = app_name.replace(".app", "")
    main_binary_path = os.path.join(app_path, executable_name)
    
    if os.path.exists(main_binary_path):
        dest_path = os.path.join(target_bin_dir, executable_name)
        shutil.copy2(main_binary_path, dest_path)
        file_size = os.path.getsize(main_binary_path) / (1024 * 1024)
        print(f"[+] Thành công! Đã trích xuất file binary chính: {executable_name} ({file_size:.2f} MB)")
        print(f"[+] Thư mục chứa kết quả: {target_bin_dir}")
    else:
        print("[-] Không tìm thấy file binary trùng tên chính xác, đang quét file thực thi lớn nhất...")
        largest_file = None
        max_size = 0
        for root, dirs, files in os.walk(app_path):
            for file in files:
                file_path = os.path.join(root, file)
                # Lọc các file không có phần mở rộng (thường là file Mach-O binary thực thi)
                if "." not in file:
                    try:
                        size = os.path.getsize(file_path)
                        if size > max_size:
                            max_size = size
                            largest_file = file_path
                    except Exception:
                        pass
        
        if largest_file:
            file_name = os.path.basename(largest_file)
            dest_path = os.path.join(target_bin_dir, file_name)
            shutil.copy2(largest_file, dest_path)
            print(f"[+] Thành công! Đã lấy file thực thi lớn nhất: {file_name} ({max_size / (1024*1024):.2f} MB)")
            print(f"[+] Thư mục chứa kết quả: {target_bin_dir}")
        else:
            print("[-] Không tìm thấy file nhị phân hợp lệ bên trong app.")

if __name__ == "__main__":
    ipa_file = input("Nhập tên file IPA (Ví dụ: tiktok.ipa): ").strip()
    extract_main_binary(ipa_file)
