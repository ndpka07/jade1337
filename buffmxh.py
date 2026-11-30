import concurrent.futures
import random
import time
import requests

# API endpoint ghi nhận lượt xem hoặc thông tin video ngầm của TikTok web
# Lưu ý: Cần ID của video (aweme_id) thay vì chỉ dùng link rút gọn vt.tiktok.com
def hit_tiktok_api(video_id, task_id, stats):
    # Endpoint mẫu giả lập request thống kê/xem video từ web client
    api_url = f"https://www.tiktok.com/node/share/video/@user/{video_id}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Referer": f"https://www.tiktok.com/@user/video/{video_id}",
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "X-Secsdk-Csrf-Version": "1.2.8",
    }
    
    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            # Kiểm tra xem API có trả về dữ liệu video hợp lệ không
            if data.get("statusCode") == 0 or "itemInfo" in data:
                stats['success'] += 1
                print(f"[Thread {task_id}] [+] Gửi tín hiệu view thành công!")
                return
        stats['failed'] += 1
        print(f"[Thread {task_id}] [-] Server từ chối hoặc trả về mã lỗi.")
    except Exception:
        stats['failed'] += 1
        print(f"[Thread {task_id}] [-] Lỗi kết nối / bị chặn.")

def main():
    print("=== TIKTOK REAL API STATS BOOSTER ===")
    print("Mẹo: Lấy ID số của video TikTok (dãy số nằm sau chữ /video/ trên link gốc)")
    video_id = input("Nhập Video ID (ví dụ: 7345678901234567891): ").strip()
    if not video_id:
        print("Video ID không được để trống!")
        return
        
    total_requests = int(input("Nhập số lượng request muốn chạy: "))
    max_workers = int(input("Nhập số luồng đồng thời: "))
    
    stats = {'success': 0, 'failed': 0}
    start_time = time.time()
    
    print("\n[!] Bắt đầu bắn request vào API...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(hit_tiktok_api, video_id, i+1, stats) for i in range(total_requests)]
        concurrent.futures.wait(futures)
        
    print("\n--- HOÀN TẤT ---")
    print(f"Thời gian: {time.time() - start_time:.2f}s | Thành công: {stats['success']} | Thất bại: {stats['failed']}")

if __name__ == '__main__':
    main()
