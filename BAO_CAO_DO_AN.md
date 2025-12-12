# BÁO CÁO ĐỒ ÁN MÔN LẬP TRÌNH PYTHON
## Nền tảng phân tích dữ liệu việc làm LinkedIn (2023–2024)

Tài liệu này mô tả đầy đủ: (1) chức năng của từng tệp (file/folder) chính trong dự án, (2) quy trình xử lý dữ liệu theo từng bước và các tệp tham gia, (3) vai trò của các đường link dịch vụ trong quy trình, (4) tổng kết hệ thống làm được gì và mục tiêu của đồ án.

Lưu ý: Tài liệu chỉ mô tả, không thay đổi logic hoặc nội dung các tệp hiện có trong hệ thống.

---

## 1) Mục tiêu và phạm vi đồ án
- Xây dựng nền tảng dữ liệu phục vụ phân tích 50.000+ bài đăng tuyển dụng LinkedIn (2023–2024).
- Tổ chức pipeline theo 3 lớp dữ liệu: Bronze → Silver → Gold.
- Điều phối xử lý bằng Dagster, mô hình hóa bởi dbt, lưu trữ trung gian trên MinIO, xử lý lớn bằng Apache Spark, trực quan hoá bằng Metabase.
- Cung cấp tài liệu, demo, và báo cáo trình bày chuyên nghiệp.

Kết quả kỳ vọng:
- Dữ liệu được nạp, làm sạch, chuẩn hóa, tổng hợp và sẵn sàng phân tích.
- Có báo cáo giao diện web (index.html) và liên kết trực tiếp tới công cụ hệ thống.
- Có ví dụ phân tích sinh biểu đồ để minh họa kết quả.

---

## 2) Chức năng từng tệp/thư mục chính (theo nhóm)

### 2.1. Gốc dự án (root)
- `docker-compose.yml`: Khởi chạy toàn bộ hạ tầng cục bộ với Docker Compose.
  - Dịch vụ chính: `etl_pipeline` (gRPC 4000), `de_psql` (PostgreSQL 5433), `de_dagster_dagit` (Dagster UI 3001), `de_dagster_daemon`, `de_mysql` (MySQL 3307), `minio` (Console 9001 / API 9002), `mc` (khởi tạo bucket), `spark-master` (7077, 8082), `spark-worker-1/2` (8081/8083), `metabase` (3000).
- `index.html`: Trang báo cáo tổng quan dự án (UI trình bày). Gồm các phần Overview, Features, Architecture, Workflow, Systems, Data Schema, Tech Stack và các link tới dịch vụ.
- `README.md`: Tài liệu kỹ thuật tổng quan (kiến trúc, cách chạy, cổng dịch vụ).
- `PROJECT.md`: Hướng dẫn mục tiêu, kịch bản demo, đầu ra mong đợi.
- `QUICKSTART.md`: Hướng dẫn bắt đầu nhanh (Windows/đa nền tảng).
- `HUONG_DAN_DEMO.md`: Hướng dẫn demo chi tiết tiếng Việt từ A→Z.
- `COMPLETION_*.md`, `INDEX.md`, `FINAL_VERIFICATION.md`: Bộ tài liệu hoàn thiện, kiểm tra và điều hướng (phục vụ báo cáo và trình bày).
- `demo.ps1`: Trình đơn PowerShell (Windows) để mở báo cáo, khởi động dịch vụ, chạy demo/analysis.
- `linkedin_dataset_downloader.py`: Tải dataset từ Kaggle về thư mục `data/` (dùng `kagglehub`).
- `run_report.py` (nếu dùng): Script tiện ích phục vụ báo cáo (không thay đổi logic ETL).
- `dev_requirements.txt`: Phụ thuộc Python phục vụ phân tích và demo cục bộ.
- `Makefile`, `.env`, `sample_env.txt`: Tiện ích và cấu hình môi trường.

### 2.2. Orchestration và cấu hình Dagster
- `dagster/`:
  - `Dockerfile`, `requirements.txt`: Môi trường Dagster/Dagit/Daemon.
- `dagster_home/`:
  - `workspace.yaml`: Trỏ Dagster UI tới code location gRPC: `etl_pipeline:4000`.
  - `dagster.yaml`: Cấu hình run coordinator, scheduler, lưu trữ log, backend Postgres cho metadata Dagster.
  - `logs/` và các thư mục .internal: Lưu log/chỉ mục.

### 2.3. Mã nguồn ETL và tài sản dữ liệu (Dagster + PySpark + IO managers)
- `etl_pipeline/` (workspace code Dagster):
  - `Dockerfile`: Build image chứa code ETL (expose gRPC 4000).
  - `pyproject.toml`, `setup.py`, `setup.cfg`: Định nghĩa package, cài đặt.
  - `requirements.txt`: Phụ thuộc cho môi trường ETL (dagster, dagit, dbt-core, dagster_dbt, pyspark, pandas, psycopg2, ...).
  - `etl_pipeline/` (package chính):
    - `__init__.py`: Khởi tạo package.
    - `constants.py`: Cấu hình đường dẫn dbt project, tạo `dbt_manifest_path` dùng cho tài sản dbt.
    - `assets/`:
      - `bronze/`: Tài sản Bronze đọc từ MySQL (ví dụ: `bronze_linkedIn_postings.py`, `bronze_linkedIn_jobs.py`, `bronze_linkedIn_companies.py`, `bronze_linkedIn_mapping.py`).
        - Đặc điểm: phân vùng tuần (`WeeklyPartitionsDefinition`), sử dụng `mysql_io_manager` để extract.
        - Đầu ra: DataFrame được ghi sang MinIO qua `minio_io_manager` (lưu trữ trung gian S3-like).
      - `silver/`: Tài sản Silver làm sạch/chuẩn hóa bằng Spark (ví dụ: `silver_linkedIn_postings.py`, ...).
        - Đặc điểm: khởi tạo `SparkSession` kết nối `spark://spark-master:7077`, làm sạch cột, xử lý null/duplicate, trả về pandas và ghi MinIO.
      - `gold/`:
        - `fact/`: Ví dụ `fact_gold_postings.py` — đọc Silver, chọn cột cần thiết, ghi Postgres qua `psql_io_manager`.
        - `dimension/`: Tạo các bảng dimension cho phân tích (industries, skills, salaries, ...).
      - `dbt/assets.py`: Định nghĩa `@dbt_assets` chạy `dbt build` dựa trên manifest từ `constants.py`.
      - `warehouse/`: Nhóm tài sản kho dữ liệu (nếu có) phục vụ tổng hợp.
    - `resources/`: Các IO manager/kết nối:
      - `mysql_io_manager.py`: Truy cập MySQL nguồn (Bronze input).
      - `minio_io_manager.py`: Lưu/đọc đối tượng từ MinIO (Bronze/Silver artifacts).
      - `psql_io_manager.py`: Ghi/đọc từ Postgres (Gold output).
      - `clickhouse_io_manager.py`: IO manager cho ClickHouse (nếu sử dụng phân tích thời gian thực).
    - `config/`: Cấu hình bổ sung (nếu có) cho assets/resources.
  - `etl_pipeline_tests/`: Unit tests cho ETL assets (pytest).
  - `linkedin_job_market/` (dbt project):
    - `dbt_project.yml`: Cấu hình dbt (models, paths, materialization = table).
    - `profiles.yml`: Hồ sơ kết nối dbt.
    - `models/`, `macros/`, `tests/`, `snapshots/`, `seeds/`, `analyses/`, `target/`: Cây dự án dbt phục vụ modeling (Silver → Gold) và tài liệu (dbt docs).

### 2.4. Khác
- `scripts/`:
  - `run_demo.py`: Orchestrator demo — kiểm tra Docker, kiểm tra port dịch vụ, gợi ý chạy các bước tiện ích.
  - `load_data.sql`, `raw_mysql_linkedin23_schema.sql`, `update_postings.sql`, `warehouse_analysis.sql`, `postgresql/`: Script SQL phục vụ khởi tạo/làm sạch/kiểm thử.
- `spark/`:
  - `Dockerfile`, `spark-defaults.conf`: Image Spark và cấu hình mặc định cho cluster.
- `data/`:
  - `linkedin_23/`: Dataset được tải về từ Kaggle (CSV, thư mục con companies/jobs/mappings ...).
- `examples/`:
  - `analysis_example.py`: Ví dụ phân tích sinh biểu đồ PNG (kết nối Postgres nếu có, fallback đọc CSV cục bộ), lưu vào `examples/output/`.
- `volumes/`:
  - Dữ liệu bền vững (persistent) cho Postgres, MinIO, MySQL, ClickHouse, ... khi chạy Docker.

---

## 3) Quy trình xử lý dữ liệu: các bước, file tham gia và luồng chuyển giao

### Tổng quan luồng
1. Nguồn dữ liệu: Kaggle → tải về `data/linkedin_23/` bằng `linkedin_dataset_downloader.py`.
2. Nạp vào MySQL (Bronze source) bằng các script SQL trong `scripts/` (qua container MySQL `de_mysql`).
3. Bronze (Extract): Các asset trong `etl_pipeline/etl_pipeline/assets/bronze/` đọc từ MySQL → ghi MinIO.
4. Silver (Transform/Clean): Các asset trong `assets/silver/` dùng Spark làm sạch/chuẩn hóa → ghi MinIO.
5. Gold (Model/Load):
   - Cách A (Dagster assets): `assets/gold/fact/*.py`, `assets/gold/dimension/*.py` đọc từ Silver → ghi Postgres qua `psql_io_manager`.
   - Cách B (dbt project): `etl_pipeline/linkedin_job_market` chạy `dbt build` (qua `assets/dbt/assets.py`) để mô hình hóa và tài liệu hóa.
6. Trực quan hóa/khai thác: Metabase kết nối Postgres (Gold) để tạo dashboard; dbt Docs để xem lineage; Dagster UI để quan sát pipeline.

### Ví dụ luồng chi tiết (Postings)
- Bronze: `etl_pipeline/etl_pipeline/assets/bronze/bronze_linkedIn_postings.py`
  - Input: MySQL bảng `postings` (partition tuần bằng `original_listed_time`).
  - Output: DataFrame ghi MinIO thông qua `minio_io_manager` với key-prefix `bronze/linkedin/postings`.
- Silver: `etl_pipeline/etl_pipeline/assets/silver/silver_linkedIn_postings.py`
  - Input: Bronze postings từ MinIO, khởi tạo SparkSession tới `spark://spark-master:7077`.
  - Xử lý: Lọc bản ghi hợp lệ, tính `med_salary` nếu bằng 0, loại trùng, chuyển về pandas.
  - Output: Ghi MinIO với key-prefix `silver/linkedin/postings`.
- Gold (fact): `etl_pipeline/etl_pipeline/assets/gold/fact/fact_gold_postings.py`
  - Input: Silver postings.
  - Xử lý: Chọn cột cần thiết, loại bỏ cột lương chi tiết nếu không dùng.
  - Output: Ghi Postgres (schema/bảng gold) qua `psql_io_manager`.
- Gold (dimension): các file trong `assets/gold/dimension/*.py` tạo bảng dim (industries, skills, salaries, ...).

### dbt (bổ trợ Gold + tài liệu hóa)
- `etl_pipeline/etl_pipeline/assets/dbt/assets.py` sử dụng `@dbt_assets` với `dbt_manifest_path` từ `constants.py` để chạy `dbt build` (tạo models/tài liệu hoá/kiểm thử theo cấu hình dbt).
- dbt giúp mô tả lineage, tiêu chuẩn hóa và kiểm thử dữ liệu lớp Gold.

### IO managers & tài nguyên
- `resources/mysql_io_manager.py`: thực hiện `extract_data(sql)` từ MySQL.
- `resources/minio_io_manager.py`: đọc/ghi dữ liệu trung gian S3-like (Bronze/Silver).
- `resources/psql_io_manager.py`: ghi/đọc dữ liệu lớp Gold vào Postgres.

---

## 4) Vai trò các đường link dịch vụ trong quy trình
- `http://localhost:3001` (Dagster WebUI): Quan sát, chạy, theo dõi pipeline (assets/runs/schedules). Dùng để kích hoạt hoặc debug từng asset theo chuỗi Bronze→Silver→Gold.
- `http://localhost:8080` (dbt Docs): Xem tài liệu mô hình, lineage, chi tiết cột/bảng của lớp Gold. Dùng để giải thích dữ liệu đi từ đâu tới đâu.
- `http://localhost:3000` (Metabase): Tạo và xem dashboard phân tích trên dữ liệu Gold (Postgres). Dùng để trình bày kết quả cho người dùng cuối.
- `http://localhost:9001` (MinIO Console): Kiểm tra dữ liệu trung gian lưu dạng object (Bronze/Silver). Dùng để xác minh kết quả từng bước xử lý.
- `http://localhost:8082` (Spark Master UI): Theo dõi job Spark (Silver/Gold transform). Dùng để đánh giá hiệu năng và trạng thái cluster.

Các link này tương ứng với từng giai đoạn trong pipeline và hỗ trợ kiểm thử, quan sát, trình bày kết quả.

---

## 5) Tổng kết đồ án: hệ thống làm được gì và mục tiêu

### Mục tiêu
- Xây dựng một nền tảng dữ liệu hoàn chỉnh cho bài toán phân tích tuyển dụng LinkedIn, có khả năng: nạp dữ liệu, lưu trữ, làm sạch, mô hình hóa và trực quan hóa.

### Hệ thống làm được gì
- Tự động hóa pipeline dữ liệu 3 lớp (Bronze→Silver→Gold) với partition theo tuần cho khả năng mở rộng.
- Lưu trữ trung gian trên MinIO (S3-like) để đảm bảo bền vững và khả năng tái xử lý.
- Làm sạch/chuẩn hóa bằng PySpark/Pandas để chuẩn bị dữ liệu phân tích.
- Mô hình hóa dữ liệu phân tích (fact/dimension) và/hoặc xây dựng bằng dbt kèm tài liệu/lineage.
- Cung cấp giao diện kiểm soát/quan sát (Dagster), tài liệu hóa (dbt Docs), trực quan phân tích (Metabase).
- Có ví dụ phân tích sinh biểu đồ PNG minh họa kết quả.

### Giá trị
- Từ dữ liệu thô Kaggle → tạo bảng phân tích chất lượng trong Postgres → trực quan trên Metabase.
- Quy trình rõ ràng, có thể thuyết trình: mỗi liên kết dịch vụ tương ứng một vai trò trong pipeline.
- Hạ tầng chạy cục bộ bằng Docker Compose, dễ tái lập môi trường.

---

## 6) Phụ lục: các luồng tương tự (cấu trúc file)
- Companies: `assets/bronze/bronze_linkedIn_companies.py` → `assets/silver/silver_linkedIn_companies.py` → `assets/gold/{fact|dimension}/...`
- Jobs: `assets/bronze/bronze_linkedIn_jobs.py` → `assets/silver/silver_linkedIn_jobs.py` → `assets/gold/{fact|dimension}/...`
- Mapping: `assets/bronze/bronze_linkedIn_mapping.py` → `assets/silver/silver_linkedIn_mapping.py` → `assets/gold/{fact|dimension}/...`

Các file dimension trong `assets/gold/dimension/` tạo bảng chiều (kỹ năng, lương, ngành nghề, phúc lợi, ...) để phục vụ truy vấn phân tích đa chiều.

---

## 7) Tài liệu và demo liên quan
- Hướng dẫn nhanh: `QUICKSTART.md` (Windows/đa nền tảng).
- Hướng dẫn demo chi tiết: `HUONG_DAN_DEMO.md` (tiếng Việt, end-to-end).
- Hướng dẫn dự án: `PROJECT.md` (mục tiêu, quy trình và đầu ra mong đợi).
- Báo cáo trình bày: `index.html` (UI hiện đại, liên kết dịch vụ trực tiếp).
- Ví dụ phân tích: `examples/analysis_example.py` (sinh biểu đồ vào `examples/output/`).

---

### Ghi chú cuối
- Tài liệu này tổng hợp từ các tệp hiện có trong dự án, nhằm phục vụ báo cáo môn học. Không có thay đổi logic code.
- Khi trình bày: mở `index.html` để giới thiệu tổng quan; dùng các link để minh hoạ pipeline; mở Metabase để xem kết quả; tham chiếu dbt Docs để giải thích lineage; dùng Dagster để minh hoạ orchestration.
