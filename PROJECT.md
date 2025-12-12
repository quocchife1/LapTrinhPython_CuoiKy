# Project: LinkedIn Jobs Market Data — Final Project Guide

Mục đích: Hoàn thiện đồ án phân tích dữ liệu dựa trên tập dữ liệu LinkedIn (2023) và cung cấp một hướng dẫn, tập lệnh demo và ví dụ phân tích để trình bày kết quả mà không thay đổi logic xử lý dữ liệu hiện có.

Nội dung bao quát:
- Mục tiêu học thuật và kết quả mong đợi.
- Hướng dẫn chạy môi trường (Docker Compose) và giao diện tích hợp (Dagster, Metabase, dbt, MinIO).
- Kịch bản demo (tập lệnh `scripts/run_demo.py`) để khởi động stack và kiểm tra trạng thái.
- Ví dụ phân tích độc lập (`examples/analysis_example.py`) dùng Postgres (nếu có) hoặc CSV cục bộ.

Phụ lục: các tệp quan trọng
- Giao diện trình bày (UI): `report.html` (tệp tĩnh sẵn có trong thư mục gốc). Sử dụng khi trình bày.
- Hướng dẫn chính: `README.md` (đã tồn tại) — chứa lệnh `docker-compose up -d` và danh sách cổng giao diện.

Các cổng dịch vụ mặc định (README):
- Dagster WebUI: http://localhost:3001
- dbt docs: http://localhost:8080
- Metabase: http://localhost:3000
- MinIO: http://localhost:9001
- Spark Master: http://localhost:8082

Kịch bản demo (tóm tắt):
1. Chuẩn bị môi trường: tạo file `.env` từ `sample_env.txt` (nếu chưa có), cài Docker/Docker Compose.
2. Khởi động stack: `docker-compose up -d` (hoặc chạy `scripts/run_demo.py` để tự động hóa)
3. (Tùy chọn) Tải dữ liệu: `python linkedin_dataset_downloader.py` (nếu cần cập nhật dữ liệu thô)
4. Tạo tài liệu dbt: vào `etl_pipeline/linkedin_job_market` và chạy `dbt docs generate` (hoặc dùng `scripts/run_demo.py` để nhắc/khởi chạy các bước khi khả dụng).
5. Mở `report.html` để trình bày giao diện tóm tắt đồ án.
6. Chạy `python examples/analysis_example.py` để tạo một vài biểu đồ mẫu (nằm trong `examples/output/`). Nếu Postgres đang chạy, script liên kết tới DB; nếu không, nó dùng `data/linkedin_23/postings.csv`.

Đầu ra mong đợi cho buổi trình bày:
- Một slide/report (tệp Markdown/HTML) mô tả pipeline (bronze → silver → gold), các kết quả phân tích chính (top công ty, kỹ năng phổ biến, phân bố lương), và demo trực tiếp giao diện `report.html`.
- Các biểu đồ mẫu (PNG) trong `examples/output/` do `examples/analysis_example.py` sinh ra.

Lưu ý về thiết lập môi trường để chạy scripts bổ sung:
- Python dependencies được bổ sung trong `dev_requirements.txt` (dùng khi cần chạy scripts cục bộ để phân tích).
- `scripts/run_demo.py` sẽ hỏi xác nhận trước khi gọi `docker-compose` hoặc chạy các bước nặng; nếu bạn thích tự chạy tay, các lệnh có trong README.

Nếu bạn muốn, tôi có thể:
- Tạo một notebook Jupyter demo với các phân tích tương tác.
- Thêm lệnh Makefile / script PowerShell để chạy toàn bộ demo trong môi trường Windows.
