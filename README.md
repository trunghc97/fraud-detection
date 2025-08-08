# Fraud Detection System 🛡️

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 📋 Tổng Quan

Hệ thống phát hiện gian lận dựa trên AI cho các giao dịch ngân hàng, sử dụng kiến trúc microservice hiện đại. Hệ thống kết hợp học máy không giám sát và có giám sát để đạt được độ chính xác cao trong việc phát hiện các giao dịch bất thường.

### 🌟 Tính Năng Chính
- **Học Máy Hai Giai Đoạn**: Mô hình không giám sát tạo nhãn giả, sau đó được tinh chỉnh bởi mô hình có giám sát
- **API RESTful**: Endpoint dự đoán thời gian thực với độ trễ thấp
- **Dashboard Trực Quan**: Giao diện Streamlit để giám sát và phân tích
- **Kiến Trúc Container**: Triển khai dễ dàng với Docker và khả năng mở rộng

## 🏗️ Kiến Trúc Kỹ Thuật

```mermaid
graph TD
    A[Dữ Liệu Giao Dịch] --> B[Trainer Service]
    B --> |Unsupervised Model| C[Pseudo-Labels]
    C --> |Supervised Model| D[Final Model]
    D --> E[Model Artifacts]
    E --> F[API Service]
    F --> G[Prediction Endpoint]
    E --> H[Dashboard Service]
    H --> I[Monitoring UI]
```

## 📁 Cấu Trúc Dự Án

```
fraud-detection/
├── trainer/             # Dịch vụ huấn luyện mô hình
│   ├── Dockerfile
│   ├── data.csv         # Dữ liệu giao dịch đầu vào
│   ├── unsupervised.py  # Mô hình không giám sát
│   ├── supervised.py    # Mô hình có giám sát
│   └── requirements.txt
├── api/                 # Dịch vụ API dự đoán
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
├── dashboard/           # Dịch vụ dashboard giám sát
│   ├── Dockerfile
│   ├── app.py
│   └── requirements.txt
├── docker-compose.yml   # Cấu hình điều phối container
└── README.md
```

## 🚀 Bắt Đầu

### Yêu Cầu Hệ Thống
- Docker >= 20.10.0
- Docker Compose >= 2.0.0
- 8GB RAM trở lên
- 20GB dung lượng ổ đĩa trống

### Cài Đặt và Chạy
1. Clone repository:
   ```bash
   git clone https://github.com/hct97/fraud-detection.git
   cd fraud-detection
   ```

2. Khởi động các dịch vụ:
   ```bash
   docker compose up --build
   ```

3. Quá trình khởi động:
   - Trainer service chạy đầu tiên (15-20 phút)
   - API service khởi động ở cổng 8000
   - Dashboard service khởi động ở cổng 8501

## 🔌 Sử Dụng API

### Endpoint Dự Đoán
- **URL**: `POST http://localhost:8000/predict`
- **Content-Type**: `application/json`

#### Request Body
```json
{
    "amount": 123456.78,
    "timestamp": "2024-08-10 14:23:00",
    "source_ip": "192.168.1.2"
}
```

#### Response
```json
{
    "anomaly": 0,  // 0: bình thường, 1: gian lận
    "confidence": 0.95
}
```

## 📊 Dashboard

Truy cập dashboard tại `http://localhost:8501`

### Tính Năng
- Bảng giao dịch với bộ lọc thời gian
- Biểu đồ phân phối bất thường
- Tải lại mô hình trong thời gian chạy
- Thống kê hiệu suất hệ thống

## 📝 Ghi Chép

### Logs
- **Trainer**: Log quá trình huấn luyện trong console
- **API**: Log mỗi request và kết quả dự đoán
- **Dashboard**: Log các sự kiện Streamlit

### Metrics
- Độ chính xác mô hình
- Thời gian phản hồi API
- Tài nguyên hệ thống

## ⚠️ Xử Lý Sự Cố

### Vấn Đề Thường Gặp
1. **Lỗi Bộ Nhớ**: Tăng Docker memory limit
2. **API Không Phản Hồi**: Kiểm tra logs của api service
3. **Mô Hình Chậm**: Xem xét scale up resources

## 🤝 Đóng Góp

Chúng tôi hoan nghênh mọi đóng góp! Xem [CONTRIBUTING.md](CONTRIBUTING.md) để biết thêm chi tiết.

## 📄 Giấy Phép

Dự án này được cấp phép theo điều khoản của Giấy phép MIT - xem file [LICENSE](LICENSE) để biết thêm chi tiết.
