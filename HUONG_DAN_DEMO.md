# 📊 HƯỚNG DẪN DEMO ĐỒ ÁN HOÀN CHỈNH
## LinkedIn Jobs Market Data Platform — Từ Đầu Đến Cuối

---

## 🎯 PHẦN 1: CHUẨN BỊ BAN ĐẦU (5 phút)

### Bước 1: Kiểm tra điều kiện tiên quyết
**Mục đích:** Đảm bảo máy tính có đầy đủ công cụ cần thiết để chạy đồ án

```powershell
# Kiểm tra Docker đã cài
docker --version
# Kỳ vọng: Docker version 20.x hoặc cao hơn

# Kiểm tra Docker Compose
docker-compose --version
# Kỳ vọng: docker-compose version 1.29 hoặc cao hơn

# Kiểm tra Python
python --version
# Kỳ vọng: Python 3.8 hoặc cao hơn
```

**Nếu thiếu gì:** Cài đặt Docker Desktop từ https://www.docker.com/products/docker-desktop

---

### Bước 2: Di chuyển vào thư mục dự án
**Mục đích:** Chuẩn bị đúng vị trí để chạy các lệnh

```powershell
cd "d:\Lập trình python\linkedin_dataplatform"
```

### Bước 3: Xem bản tóm tắt dự án
**Mục đích:** Hiểu rõ mục tiêu và quy mô của đồ án trước khi demo

```powershell
# Mở và đọc tệp hướng dẫn chính
notepad PROJECT.md
```

**Nội dung:** File này giải thích:
- Mục tiêu của dự án (phân tích 50.000+ bài đăng công việc LinkedIn)
- Các lớp xử lý dữ liệu (Bronze → Silver → Gold)
- Workflow của pipeline
- Cổng dịch vụ (ports) của các hệ thống

---

## 🎬 PHẦN 2: KHỞI ĐỘNG CÁC DỊCH VỤ (15 phút)

### Bước 4: Khởi động Docker Compose
**Mục đích:** Khởi động toàn bộ hệ thống gồm 8 dịch vụ (MySQL, PostgreSQL, Dagster, Metabase, dbt, MinIO, Spark, ClickHouse)

```powershell
# Khởi động tất cả container
docker-compose up -d
```

**Chờ 10-15 giây** để tất cả dịch vụ khởi động xong.

**Kiểm tra trạng thái:**
```powershell
docker-compose ps
```

**Kỳ vọng:** Tất cả container có trạng thái `Up`

```
NAME              STATUS
de_mysql          Up 20 seconds
de_postgres       Up 18 seconds
de_dagster        Up 15 seconds
de_metabase       Up 12 seconds
de_clickhouse     Up 10 seconds
de_minio          Up 8 seconds
de_spark          Up 5 seconds
```

**Mục đích của từng dịch vụ:**
- **MySQL** (cổng 3306): Lưu dữ liệu thô từ Kaggle
- **PostgreSQL** (cổng 5433): Lưu dữ liệu đã xử lý (lớp Gold)
- **Dagster** (cổng 3001): Điều phối workflows, lập lịch job
- **Metabase** (cổng 3000): Tạo dashboard phân tích
- **MinIO** (cổng 9001): Lưu trữ dữ liệu trung gian (tương tự AWS S3)
- **Spark** (cổng 8082): Xử lý dữ liệu phân tán
- **ClickHouse** (cổng 8123): Database phân tích thời gian thực
- **dbt** (cổng 8080): Tạo tài liệu biến đổi dữ liệu

---

### Bước 5: Kiểm tra kết nối dịch vụ
**Mục đích:** Xác nhận tất cả dịch vụ đang chạy và có thể truy cập được

```powershell
python scripts/run_demo.py
```

**Script sẽ:**
1. Kiểm tra Docker Compose có chạy không
2. Kiểm tra kết nối tới từng port (3001, 3000, 8080, 9001, 8082)
3. Hiển thị trạng thái kết nối
4. Hỏi có muốn chạy thêm bước tùy chọn không (dbt docs, phân tích)

**Kỳ vọng:**
```
Checking Docker services...
✓ Dagster ready at http://localhost:3001
✓ Metabase ready at http://localhost:3000
✓ dbt docs ready at http://localhost:8080
✓ MinIO ready at http://localhost:9001
✓ Spark ready at http://localhost:8082
```

---

## 🎨 PHẦN 3: TRÌNH BÀY GIAO DIỆN DỰ ÁN (10 phút)

### Bước 6: Mở báo cáo dự án (report.html)
**Mục đích:** Hiển thị tóm tắt đồ án với:
- Kiến trúc hệ thống
- Các thành phần chính
- Links trực tiếp tới các dịch vụ

```powershell
# Cách 1: Mở trực tiếp file HTML
Start-Process "index.html"

# Cách 2: Mở bằng trình duyệt (nếu cách 1 không hoạt động)
Start-Process "chrome.exe" "d:\Lập trình python\linkedin_dataplatform\index.html"

# Cách 3: Nếu gặp vấn đề auto-reload
python server.py 7777
# Rồi mở browser và vào: http://localhost:7777
```

**Giao diện sẽ hiển thị:**
- 📋 Tổng quan dự án
- 🏗️ Kiến trúc (Bronze → Silver → Gold layers)
- 🔄 Workflow (cách dữ liệu chảy qua hệ thống)
- 🛠️ Hệ thống tích hợp (links tới các dịch vụ)
- 📊 Schema dữ liệu

**Cách điều hướng:**
- ⬅️➡️ Dùng phím mũi tên để chuyển section
- 🖱️ Click vào tiêu đề để chuyển đến section đó
- 🔗 Click vào các link để mở dịch vụ (Dagster, Metabase, etc.)

---

### Bước 7: Khám phá từng section của báo cáo
**Mục đích:** Giải thích từng thành phần của dự án

#### Section 1: Tổng Quan (Overview)
- Giải thích: Dự án phân tích 50.000+ bài đăng công việc LinkedIn
- Kỳ vọng: Hiển thị tên, mô tả, và các công nghệ chính

#### Section 2: Tính Năng (Features)
- Giải thích: Các khả năng chính của dự án
- Kỳ vọng: 5-6 tính năng chính được liệt kê

#### Section 3: Kiến Trúc (Architecture)
- Giải thích: 
  - **Bronze Layer** (lớp thô): Dữ liệu gốc từ MySQL
  - **Silver Layer** (lớp sạch): Dữ liệu đã làm sạch, chuẩn hóa
  - **Gold Layer** (lớp vàng): Dữ liệu cuối cùng sẵn sàng phân tích
- Kỳ vọng: Hình ảnh 3 lớp xử lý dữ liệu

#### Section 4: Workflow
- Giải thích: Quy trình từ dữ liệu thô đến báo cáo cuối cùng
- Kỳ vọng: 5-6 bước workflow được giải thích

#### Section 5: Hệ Thống Tích Hợp (Systems)
- Giải thích: 5 dịch vụ chính và chức năng của chúng
- Kỳ vọng: Cards hiển thị 5 dịch vụ với links

#### Section 6: Schema Dữ Liệu (Data Schema)
- Giải thích: Cấu trúc các bảng dữ liệu chính
- Kỳ vọng: Danh sách các bảng (job_postings, companies, benefits, etc.)

#### Section 7: Tech Stack
- Giải thích: Các công nghệ sử dụng
- Kỳ vọng: Danh sách 15+ công nghệ

---

## 🔗 PHẦN 4: KHÁM PHÁ CÁC DỊCH VỤ TÍCH HỢP (20 phút)

### Bước 8: Truy cập Dagster (Orchestration)
**Mục đích:** Xem workflow tự động hóa, lịch chạy job, và trạng thái thực thi

**URL:** http://localhost:3001

**Những gì sẽ thấy:**
1. **Runs** - Danh sách các lần chạy job
   - Hiển thị thời gian chạy, trạng thái (Success/Failed)
   - Có thể click vào để xem chi tiết

2. **Assets** - Các tài sản dữ liệu
   - Bảng, file, models được tạo ra
   - Thứ tự thực thi: Bronze → Silver → Gold

3. **Schedules** - Lịch chạy tự động
   - Thường chạy hàng ngày hoặc hàng giờ
   - Có thể trigger manually (chạy ngay)

**Ý nghĩa:**
- Dagster là "trung tâm điều khiển" của toàn bộ pipeline
- Nó đảm bảo dữ liệu được xử lý theo đúng thứ tự
- Tự động chạy lại nếu có lỗi

---

### Bước 9: Truy cập Metabase (Analytics Dashboard)
**Mục đích:** Xem các biểu đồ phân tích, thống kê công việc, lương, etc.

**URL:** http://localhost:3000

**Đăng nhập:**
- Email: `admin@metabase.com`
- Password: `metabase123` (hoặc theo `.env` file)

**Những gì sẽ thấy:**
1. **Home** - Dashboard chính
   - Biểu đồ công ty tuyển dụng nhiều nhất
   - Phân bố lương theo kỹ năng
   - Xu hướng remote work

2. **Databases** - Kết nối dữ liệu
   - PostgreSQL (lớp Gold)
   - Có thể tạo query tùy chỉnh

3. **Collections** - Nhóm Dashboard
   - LinkedIn Analysis
   - Salary Analysis
   - Tech Skills

**Ý nghĩa:**
- Metabase là công cụ hiển thị dữ liệu cho người dùng cuối
- Không cần code, chỉ cần click để xem báo cáo
- Có thể chia sẻ link dashboard với người khác

---

### Bước 10: Truy cập dbt Docs (Data Lineage)
**Mục đích:** Xem cách dữ liệu được biến đổi từ Silver sang Gold

**URL:** http://localhost:8080

**Những gì sẽ thấy:**
1. **Models** - Danh sách tất cả SQL models
   - `stg_postings` - Staging postings từ Silver
   - `fct_jobs` - Fact table công việc
   - `dim_companies` - Dimension table công ty
   - `dim_skills` - Dimension table kỹ năng

2. **Lineage** - Biểu đồ quan hệ
   - Mũi tên từ source sang destination
   - Hiển thị cách dữ liệu chảy qua hệ thống

3. **Documentation** - Tài liệu từng cột dữ liệu
   - Tên cột
   - Kiểu dữ liệu
   - Ý nghĩa
   - Ràng buộc (unique, not null, etc.)

**Ý nghĩa:**
- dbt là công cụ biến đổi dữ liệu (T trong ETL)
- Giống như "công thức nấu ăn" để tạo ra bảng cuối cùng
- Dễ dàng xem được dữ liệu từ đâu, xử lý thế nào

---

### Bước 11: Truy cập MinIO (Object Storage)
**Mục đích:** Xem dữ liệu trung gian được lưu ở đâu (tương tự AWS S3)

**URL:** http://localhost:9001

**Đăng nhập:**
- Username: `minioadmin`
- Password: `minioadmin`

**Những gì sẽ thấy:**
1. **Buckets** - Các "thư mục" lưu trữ
   - `bronze` - Dữ liệu thô (CSV từ Kaggle)
   - `silver` - Dữ liệu đã làm sạch (Parquet format)
   - `warehouse` - Dữ liệu backup

2. **Files** - Các file trong từng bucket
   - Format: Parquet (hiệu quả hơn CSV)
   - Dung lượng: GB

**Ý nghĩa:**
- MinIO là "kho lưu trữ" của hệ thống
- Thay thế cho AWS S3 (chi phí thấp hơn)
- Lưu trữ dữ liệu trung gian để xử lý phân tán

---

### Bước 12: Truy cập Spark Master UI (Processing)
**Mục đích:** Xem trạng thái xử lý dữ liệu phân tán

**URL:** http://localhost:8082

**Những gì sẽ thấy:**
1. **Cluster** - Thông tin cluster Spark
   - Master URL
   - Worker nodes
   - Available memory, cores

2. **Applications** - Các job đang chạy
   - Driver program
   - Executor processes
   - Task completion rate

**Ý nghĩa:**
- Spark giúp xử lý dữ liệu lớn nhanh chóng
- Phân tán công việc trên nhiều máy (nodes)
- Thích hợp cho dữ liệu >10GB

---

## 📊 PHẦN 5: PHÂN TÍCH DỮ LIỆU & TẠO BIỂU ĐỒ (10 phút)

### Bước 13: Chạy script phân tích
**Mục đích:** Tạo các biểu đồ thống kê từ dữ liệu LinkedIn

```powershell
python examples/analysis_example.py
```

**Script sẽ:**
1. Kết nối tới PostgreSQL (nếu có)
2. Nếu kết nối thất bại, đọc từ file CSV cục bộ
3. Tạo 5-6 biểu đồ PNG
4. Lưu vào `examples/output/`

**Thời gian:** 30-60 giây

**Kỳ vọng:**
```
Loading data from PostgreSQL...
Connected to database
Reading job postings...
Generating charts...
  ✓ Top 10 Companies by Posting Count
  ✓ Salary Distribution by Experience Level
  ✓ Remote vs On-site Distribution
  ✓ Top 10 Skills Required
  ✓ Job Types Distribution
Saving charts to examples/output/
Done!
```

---

### Bước 14: Xem các biểu đồ được tạo ra
**Mục đích:** Thấy kết quả phân tích dưới dạng hình ảnh

```powershell
# Mở thư mục chứa biểu đồ
Start-Process "explorer" "examples/output"
```

**Các biểu đồ sẽ bao gồm:**

1. **Top 10 Companies by Posting Count**
   - Hiển thị: Công ty nào tuyển dụng nhiều nhất
   - Ý nghĩa: Biết các "ông lớn" công nghệ
   - Ví dụ: Google, Meta, Amazon, Microsoft...

2. **Salary Distribution by Experience Level**
   - Hiển thị: Mức lương theo kinh nghiệm (Entry, Associate, Senior, Executive)
   - Ý nghĩa: Lương tăng bao nhiêu khi có kinh nghiệm
   - Dạng: Box plot hoặc histogram

3. **Remote vs On-site Distribution**
   - Hiển thị: % công việc cho phép làm remote
   - Ý nghĩa: Xu hướng làm việc từ xa
   - Dạng: Pie chart

4. **Top 10 Skills Required**
   - Hiển thị: Kỹ năng được yêu cầu nhiều nhất
   - Ý nghĩa: Nên học kỹ năng nào để có việc
   - Ví dụ: Python, Java, SQL, AWS, etc.

5. **Job Types Distribution**
   - Hiển thị: Fulltime vs Parttime vs Contract
   - Ý nghĩa: Loại công việc nào phổ biến nhất
   - Dạng: Bar chart

---

## 🔍 PHẦN 6: KIỂM TRA DỮ LIỆU TRONG DATABASE (10 phút)

### Bước 15: Kết nối tới PostgreSQL
**Mục đích:** Xem dữ liệu cuối cùng trong lớp Gold (bảng analytics)

**Sử dụng DBeaver hoặc command line:**

```powershell
# Cách 1: Dùng DBeaver (GUI)
# Tải từ: https://dbeaver.io/
# Host: localhost
# Port: 5433
# Database: postgres
# Username: admin
# Password: admin123

# Cách 2: Dùng command line (psql)
docker exec -it de_postgres psql -U admin -d postgres
```

**Các query để kiểm tra:**

```sql
-- Xem số lượng công việc
SELECT COUNT(*) FROM fct_jobs;
-- Kỳ vọng: 50,000+

-- Xem công ty tuyển dụng nhiều nhất
SELECT company_name, COUNT(*) as job_count
FROM fct_jobs
GROUP BY company_name
ORDER BY job_count DESC
LIMIT 10;

-- Xem lương trung bình theo kinh nghiệm
SELECT experience_level, AVG(median_salary) as avg_salary
FROM fct_jobs
WHERE median_salary > 0
GROUP BY experience_level
ORDER BY avg_salary DESC;

-- Xem kỹ năng phổ biến nhất
SELECT skill_name, COUNT(*) as frequency
FROM fct_job_skills
GROUP BY skill_name
ORDER BY frequency DESC
LIMIT 20;
```

**Ý nghĩa:**
- Xác minh dữ liệu đã được xử lý đúng
- Xem kết quả phân tích chi tiết
- Có thể tạo query tùy chỉnh cho báo cáo

---

## 📁 PHẦN 7: KIỂM TRA STRUCTURE DỰ ÁN (5 phút)

### Bước 16: Xem cấu trúc thư mục
**Mục đích:** Hiểu rõ mỗi thành phần của dự án nằm ở đâu

```powershell
tree /L 3 /A
```

**Cấu trúc chính:**

```
linkedin_dataplatform/
├── docker-compose.yml          ← Định nghĩa tất cả dịch vụ
├── index.html                  ← Báo cáo giao diện
├── PROJECT.md                  ← Hướng dẫn dự án
├── README.md                   ← Tài liệu chính
├── QUICKSTART.md               ← Bắt đầu nhanh
├── HUONG_DAN_DEMO.md           ← File này
│
├── etl_pipeline/               ← Code ETL chính
│   ├── assets/                 ← Python code cho Bronze/Silver
│   ├── linkedin_job_market/    ← dbt models (Silver→Gold)
│   │   ├── models/
│   │   │   ├── staging/        ← Staging tables
│   │   │   ├── marts/          ← Business tables (facts & dimensions)
│   │   │   └── intermediate/   ← Bảng trung gian
│   │   ├── tests/              ← Test dữ liệu
│   │   └── dbt_project.yml
│   └── requirements.txt
│
├── scripts/                    ← Các script tiện ích
│   ├── run_demo.py             ← Demo orchestrator
│   └── *.sql                   ← SQL setup scripts
│
├── examples/                   ← Ví dụ và phân tích
│   ├── analysis_example.py     ← Script phân tích
│   └── output/                 ← Biểu đồ được tạo ra
│
├── data/                       ← Dữ liệu cục bộ
│   └── linkedin_23/
│       ├── postings.csv        ← Dữ liệu CSV
│       ├── companies.csv
│       ├── benefits.csv
│       └── ...
│
└── volumes/                    ← Dữ liệu container Docker
    ├── mysql/
    ├── postgresql/
    ├── clickhouse/
    └── minio/
```

---

## 🎓 PHẦN 8: GIẢI THÍCH KIẾN TRÚC CHI TIẾT (10 phút)

### Bước 17: Hiểu Pipeline dữ liệu

#### Etapa 1: Bronze Layer (Dữ Liệu Thô)
**Vị trí:** MySQL (container `de_mysql`)
**Dữ liệu:** CSV từ Kaggle được load vào MySQL
**Bảng chính:**
- `job_postings` - 50,000+ bài đăng công việc
- `companies` - 20,000+ công ty
- `benefits` - Danh sách phúc lợi

**SQL:**
```sql
-- CSV được load vào MySQL bằng lệnh
LOAD DATA LOCAL INFILE '/tmp/linkedin_23/job_postings.csv'
INTO TABLE job_postings
FIELDS TERMINATED BY ','
IGNORE 1 LINES;
```

#### Stage 2: Silver Layer (Dữ Liệu Sạch)
**Vị trí:** MinIO (S3-like storage)
**Công cụ:** PySpark hoặc Pandas
**Quy trình:**
1. Đọc dữ liệu từ MySQL
2. Làm sạch:
   - Xóa rows có giá trị NULL
   - Chuẩn hóa kiểu dữ liệu
   - Xóa duplicate
3. Lưu thành Parquet (hiệu quả hơn CSV)

**Ví dụ:**
```python
df = spark.read.jdbc(mysql_url, "job_postings", connection_properties)
df_clean = df.dropna().drop_duplicates()
df_clean.write.parquet("s3://silver/job_postings")
```

#### Stage 3: Gold Layer (Dữ Liệu Phân Tích)
**Vị trí:** PostgreSQL (container `de_postgres`)
**Công cụ:** dbt (SQL)
**Bảng:**
- `fct_jobs` - Fact table công việc
  - job_id, company_id, title, salary, location, etc.
- `dim_companies` - Dimension table công ty
  - company_id, name, industry, country, etc.
- `dim_skills` - Dimension table kỹ năng
  - skill_id, skill_name, category

**dbt Model:**
```sql
-- models/marts/fct_jobs.sql
SELECT
  j.job_id,
  j.company_id,
  c.company_name,
  j.title,
  j.salary_median,
  j.location
FROM {{ ref('stg_postings') }} j
LEFT JOIN {{ ref('dim_companies') }} c
  ON j.company_id = c.company_id
WHERE j.deleted_at IS NULL
```

### Bước 18: Hiểu vai trò của từng công nghệ

**Python/PySpark** (Bronze → Silver)
- Đọc dữ liệu từ MySQL
- Làm sạch, transform
- Lưu vào MinIO

**dbt** (Silver → Gold)
- Viết SQL để tạo analytics tables
- Kiểm tra dữ liệu (tests)
- Tạo tài liệu (docs)

**PostgreSQL** (Gold Layer)
- Lưu trữ bảng analytics cuối cùng
- Được Metabase truy cập để vẽ dashboard

**Dagster** (Orchestration)
- Lên lịch chạy Python job
- Chạy dbt models
- Xử lý lỗi, retry

**Metabase** (Visualization)
- Query dữ liệu từ PostgreSQL
- Vẽ dashboard, biểu đồ
- Chia sẻ báo cáo

---

## 💡 PHẦN 9: Q&A - CÂU HỎI THƯỜNG GẶP

### Câu hỏi 1: Tại sao cần 3 lớp (Bronze, Silver, Gold)?
**Trả lời:**
- **Bronze:** Backup dữ liệu gốc (phòng trường hợp cần khôi phục)
- **Silver:** Dữ liệu sạch, chuẩn hóa (tái sử dụng cho nhiều phân tích)
- **Gold:** Dữ liệu cuối cùng, tối ưu cho analytics (nhanh, sạch)

### Câu hỏi 2: Dữ liệu được cập nhật bao lâu một lần?
**Trả lời:**
- Theo cấu hình Dagster schedule (thường hàng ngày)
- Có thể trigger thủ công trong Dagster UI

### Câu hỏi 3: Nếu MySQL bị lỗi sẽ như thế nào?
**Trả lời:**
- Dagster sẽ bắt lỗi và ghi log
- Có thể retry tự động hoặc thủ công
- MinIO vẫn có bản backup của Silver layer

### Câu hỏi 4: Có thể thêm dữ liệu mới không?
**Trả lời:**
- Có! Upload CSV mới vào MySQL
- Chạy Dagster job lại
- Dữ liệu sẽ được xử lý qua 3 lớp

### Câu hỏi 5: Tại sao cần MinIO nếu đã có PostgreSQL?
**Trả lời:**
- MinIO lưu trữ dữ liệu thô/trung gian (backup)
- PostgreSQL lưu dữ liệu cuối cùng (dùng để query)
- Nếu PostgreSQL bị xóa, có thể rebuild từ MinIO

---

## 🏁 PHẦN 10: KẾT LUẬN DEMO (5 phút)

### Bước 19: Tóm tắt những gì đã demo

**Bạn vừa xem:**
1. ✅ Khởi động 8 dịch vụ Docker
2. ✅ Giao diện báo cáo chuyên nghiệp
3. ✅ Dagster - Điều phối workflow
4. ✅ Metabase - Dashboard phân tích
5. ✅ dbt - Biến đổi dữ liệu
6. ✅ MinIO - Lưu trữ dữ liệu
7. ✅ Spark - Xử lý phân tán
8. ✅ PostgreSQL - Database analytics
9. ✅ Script phân tích - Tạo biểu đồ

**Số liệu dự án:**
- 📊 **50,000+** bài đăng công việc
- 🏢 **20,000+** công ty
- 🌍 **15+** quốc gia
- 💼 **1,000+** kỹ năng khác nhau
- 📈 **8** dịch vụ tích hợp

**Công nghệ sử dụng:**
- ETL: Python, PySpark
- Transformation: dbt
- Orchestration: Dagster
- Database: MySQL, PostgreSQL, ClickHouse
- Storage: MinIO
- Analytics: Metabase
- Processing: Apache Spark

---

### Bước 20: Các bước tiếp theo nếu muốn phát triển tiếp

```markdown
1. **Thêm dashboard mới** → Metabase
   - Tạo charts theo nhu cầu
   - Chia sẻ với team

2. **Thêm dbt models mới** → etl_pipeline/linkedin_job_market/
   - Tạo bảng phân tích mới
   - Thêm tests để kiểm tra dữ liệu

3. **Tối ưu hiệu suất** → dbt, Spark
   - Tạo indexes
   - Tối ưu SQL queries

4. **Thêm alert** → Dagster
   - Cảnh báo khi job fail
   - Cảnh báo khi dữ liệu bất thường

5. **Publish API** → Flask/FastAPI
   - Cho phép client query dữ liệu
   - Cache kết quả

6. **Real-time analytics** → Kafka + ClickHouse
   - Xử lý dữ liệu stream
   - Dashboard real-time
```

---

## 📚 TÀI LIỆU THAM KHẢO

**Bên trong project:**
- `README.md` - Tài liệu kỹ thuật
- `PROJECT.md` - Hướng dẫn dự án
- `COMPLETION_CHECKLIST.md` - Danh sách hoàn thành

**Công nghệ chính:**
- [Dagster Docs](https://docs.dagster.io/)
- [dbt Docs](https://docs.getdbt.com/)
- [Metabase Docs](https://www.metabase.com/docs/)
- [PySpark Docs](https://spark.apache.org/docs/latest/api/python/)
- [MinIO Docs](https://docs.min.io/)

---

## ✅ KIỂM DANH SÁCH TRƯỚC KHI DEMO

- [ ] Docker đã cài và chạy
- [ ] Chạy `docker-compose up -d` thành công
- [ ] Tất cả 8 container đang chạy
- [ ] Mở được index.html
- [ ] Truy cập được Dagster (localhost:3001)
- [ ] Truy cập được Metabase (localhost:3000)
- [ ] Truy cập được dbt (localhost:8080)
- [ ] Chạy được `python scripts/run_demo.py`
- [ ] Chạy được `python examples/analysis_example.py`
- [ ] Có các biểu đồ trong `examples/output/`

---

**Chúc bạn demo thành công! 🎉**

*Nếu gặp vấn đề, xem `QUICKSTART.md` phần Troubleshooting hoặc liên hệ với team dev.*
