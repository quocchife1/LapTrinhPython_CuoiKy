#!/usr/bin/env python3
"""
Server chạy báo cáo dự án LinkedIn Jobs Market Data Platform
Phục vụ file index.html tĩnh và các tài nguyên liên quan.
"""

import http.server
import socketserver
import os
import sys
import webbrowser
from pathlib import Path
from threading import Timer

# Cấu hình
PORT = 8000
DIRECTORY = Path(__file__).parent
HTML_FILE = "index.html"

def open_browser():
    """Tự động mở trình duyệt sau khi server khởi động"""
    url = f"http://127.0.0.1:{PORT}/{HTML_FILE}"
    print(f"🌍 Đang mở trình duyệt tại: {url}")
    webbrowser.open(url)

def run_server(port=PORT):
    """Khởi động server HTTP"""
    
    # Đảm bảo làm việc trong thư mục chứa file script
    os.chdir(DIRECTORY)
    
    # Kiểm tra xem file index.html có tồn tại không
    if not (DIRECTORY / HTML_FILE).exists():
        print(f"❌ Lỗi: Không tìm thấy file '{HTML_FILE}' trong thư mục này!")
        print("   Vui lòng tạo file index.html trước khi chạy.")
        return

    # Sử dụng Handler mặc định (Hỗ trợ tốt file tĩnh và không chặn kết nối)
    handler_class = http.server.SimpleHTTPRequestHandler
    
    # Cho phép tái sử dụng port ngay lập tức (tránh lỗi Address in use)
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.TCPServer(("", port), handler_class) as httpd:
            print(f"🚀 Server báo cáo đang chạy tại: http://127.0.0.1:{port}")
            print(f"📁 Thư mục gốc: {DIRECTORY}")
            print(f"✅ Trạng thái: Ổn định (Standard HTTP Server)")
            print(f"💡 Nhấn Ctrl+C để dừng server\n")
            
            # Đặt lịch mở trình duyệt sau 1 giây
            Timer(1, open_browser).start()
            
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 98 or e.errno == 10048: # Address already in use
            print(f"❌ Lỗi: Port {port} đang bị chiếm dụng.")
            print("   Hãy thử tắt các chương trình python khác hoặc đổi port.")
        else:
            print(f"❌ Lỗi khởi động server: {e}")
            
    except KeyboardInterrupt:
        print("\n✋ Đã dừng server báo cáo.")
        sys.exit(0)

if __name__ == '__main__':
    # Lấy port từ tham số dòng lệnh nếu có
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    run_server(port)