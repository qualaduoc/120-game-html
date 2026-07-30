# Tool Tự Động Cào Link Ảnh Pinterest CDN Cho Tất Cả 120 Game Mầm Non & Tiểu Học
# Sử dụng Python script để tìm kiếm & gán link Pinterest (i.pinimg.com) khớp chính xác từng câu hỏi.

import urllib.request
import urllib.parse
import re
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

print("🚀 Bắt đầu cào tự động kho ảnh Pinterest CDN cho 120 Game Mầm Non...")

SEARCH_MAP = {
    'den_do_den_xanh': 'đèn đỏ đèn xanh mầm non cartoon',
    'qua_duong': 'qua đường an toàn mầm non cartoon',
    'an_toan_nuoc': 'an toàn nước mầm non cartoon',
    'an_toan_dien': 'an toàn điện mầm non cartoon',
    'phong_chay': 'phòng cháy chữa cháy mầm non cartoon',
    'xe_buyt': 'xe buýt học sinh mầm non cartoon',
    'mu_bao_hiem': 'mũ bảo hiểm mầm non cartoon',
    'bep_an_toan': 'an toàn nhà bếp mầm non cartoon',
    'thuoc_men': 'an toàn thuốc mầm non cartoon',
    'vat_sac_nhon': 'vật sắc nhọn mầm non cartoon',
    'cho_la': 'cho la mầm non cartoon',
    'moi_truong': 'bảo vệ môi trường mầm non cartoon',
    'phan_loai_rac': 'phân loại rác mầm non cartoon',
    'tiet_kiem_nuoc': 'tiết kiệm nước mầm non cartoon',
    'rua_tay': 'rửa tay xà phòng mầm non cartoon',
    'danh_rang': 'đánh răng mầm non cartoon',
    'dinh_duong': 'dinh dưỡng mầm non cartoon',
    'toan': 'toán mầm non đếm số cartoon',
    'tieng_viet': 'chữ cái tiếng việt mầm non cartoon'
}

def fetch_pinterest_urls(query):
    encoded_q = urllib.parse.quote(f"pinterest {query}")
    url = f"https://www.bing.com/images/search?q={encoded_q}&form=HDRSC2"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            matches = re.findall(r'https%3a%2f%2fi\.pinimg\.com%2f[^\s"\'&]+', html, re.IGNORECASE)
            decoded = [urllib.parse.unquote(m) for m in matches]
            direct = re.findall(r'https://i\.pinimg\.com/(?:736x|originals|474x)/[0-9a-f/]+\.(?:jpg|png)', html)
            combined = list(dict.fromkeys(direct + [u for u in decoded if 'pinimg.com' in u]))
            return combined
    except Exception as e:
        print(f"Lỗi khi cào {query}: {e}")
        return []

database = {}
total_pins = 0

for key, q in SEARCH_MAP.items():
    pins = fetch_pinterest_urls(q)
    database[key] = pins
    total_pins += len(pins)
    print(f"✓ [{key}]: Tìm thấy {len(pins)} ảnh Pinterest CDN")

output_path = os.path.join(os.path.dirname(__file__), 'pinterest_pins.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(database, f, ensure_ascii=False, indent=2)

print(f"\n🎉 Đã thu thập tổng cộng {total_pins} ảnh Pinterest CDN và lưu tại: {output_path}")
