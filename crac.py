
import time
import sys
import urllib3
import os
from datetime import datetime
from typing import Optional, Tuple
import requests

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

try:
    from colorama import init as colorama_init
    colorama_init(autoreset=True)
except Exception:
    pass

den   = "\033[1;90m"
luc   = "\033[1;32m"
trang = "\033[1;37m"
do    = "\033[1;31m"
vang  = "\033[1;33m"
tim   = "\033[1;35m"
lamd  = "\033[1;34m"
lam   = "\033[1;36m"
hong  = "\033[1;95m"
reset = "\033[0m"

thanh_dep = trang + "~" + do + "[" + luc + "DEVNVIOS.IO.VN" + do + "] " + trang + "➩ " + luc
API_URLS = [
    "https://chinh.grarena.eu.org/ulp.php",
    "https://keyherlyswar.x10.mx/Apidocs/reg/reglq.php"
]
TIMEOUT = 15
DELAY_BETWEEN = 0
MAX_RETRIES = 3
OUTPUT_FILE = "acclienquan.txt"  # lưu vào file txt cố định


def ask_positive_int(prompt: str) -> int:
    while True:
        raw = input(luc + prompt + vang).strip()
        print(reset, end="")
        try:
            n = int(raw)
            if n <= 0:
                print(do + "Vui lòng nhập một số nguyên dương." + reset)
                continue
            return n
        except ValueError:
            print(do + "Không hợp lệ. Hãy nhập số." + reset)


def create_garena_account(session: requests.Session) -> Tuple[bool, Optional[str], Optional[str], str]:
    """Tự động duyệt qua danh sách API để lấy tài khoản."""
    for api_url in API_URLS:
        try:
            res = session.get(api_url, timeout=TIMEOUT, verify=False)
            if res.status_code != 200:
                continue

            # 1. Thử phân tích định dạng JSON
            try:
                data = res.json()
                
                # Cấu trúc: {"result": [{"account": "...", "password": "..."}]}
                if isinstance(data, dict) and data.get("result"):
                    result_data = data.get("result")
                    if isinstance(result_data, list) and len(result_data) > 0:
                        info = result_data[0]
                        u = info.get("account") or info.get("username")
                        p = info.get("password")
                        if u and p:
                            return True, str(u).strip(), str(p).strip(), "OK"
                    
                    elif isinstance(result_data, dict):
                        raw = result_data.get("data")
                        if raw and "|" in str(raw):
                            u, p = str(raw).split("|")[:2]
                            return True, u.strip(), p.strip(), "OK"

                # Cấu trúc: {"result": {"success": true, "data": "user|pass"}}
                if isinstance(data, dict) and data.get("data"):
                    raw = data.get("data")
                    if isinstance(raw, str) and "|" in raw:
                        u, p = raw.split("|")[:2]
                        return True, u.strip(), p.strip(), "OK"

            except Exception:
                pass

            # 2. Thử phân tích dạng Văn bản thuần (acc|pass)
            text_data = res.text.strip()
            if "|" in text_data:
                parts = text_data.split("|")
                if len(parts) >= 2:
                    return True, parts[0].strip(), parts[1].strip(), "OK"

        except requests.RequestException:
            continue

    return False, None, None, "Tất cả các server API đều không phản hồi."

def countdown(seconds: int):
    for s in range(seconds, 0, -1):
        print(f"{den}  {s:2d}s...   {reset}", end="\r", flush=True)
        time.sleep(1)
    print(" " * 20, end="\r")


def main():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{thanh_dep}{trang}TOOL SCAN ACC LIÊN QUÂN VIP {den}\n")

    qty = ask_positive_int("Nhập số lượng acc scan: ")

    created = 0
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0 (compatible; RegGarenaBot/1.0)"})

    try:
        for i in range(1, qty + 1):
            print(f"\n{thanh_dep}{lam}Bắt đầu scan tài khoản {trang}[{vang}{i}{trang}/{vang}{qty}{trang}]{reset}")
            ok = False
            username = password = None

            for attempt in range(1, MAX_RETRIES + 1):
                print(f"{den}  → Thử lần {attempt}/{MAX_RETRIES}...{reset}")
                ok, username, password, _ = create_garena_account(session)
                if ok:
                    break
                else:
                    print(f"{do}  ✗ Thất bại, thử lại...{reset}")
                    if attempt < MAX_RETRIES:
                        time.sleep(2 * attempt)

            if ok and username and password:
                created += 1
                print(f"{luc}  ✓ Scan thành công!{reset}")
                print(f"{trang}     👤 Username: {hong}{username}{reset}")
                print(f"{trang}     🔑 Password: {hong}{password}{reset}")

                with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
                    f.write(f"{username} | {password}\n")
            else:
                print(f"{do}  ❌ Không thể scan tài khoản.{reset}")

            if i < qty:
                print(f"{vang}⏳ Đợi {DELAY_BETWEEN} giây trước khi scan acc tiếp theo...{reset}")
                countdown(DELAY_BETWEEN)

    except KeyboardInterrupt:
        print(f"\n{do}⛔ Đã dừng theo yêu cầu (Ctrl+C).{reset}")

    print(f"\n{thanh_dep}{trang}Hoàn tất. Scan thành công: {luc}{created}{trang}/{vang}{qty}{reset}")
    print(f"{thanh_dep}{trang}Danh sách đã lưu tại: {lam}{OUTPUT_FILE}{reset}")


if __name__ == "__main__":
    main()


