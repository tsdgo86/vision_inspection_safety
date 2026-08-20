# Hướng dẫn chạy Hệ thống Vision Inspection Safety

Tài liệu này hướng dẫn cách build và chạy hệ thống Vision Inspection Safety. 

## Yêu cầu trước khi chạy

1. Hãy đảm bảo Docker Desktop đang mở.
2. Cập nhật gói thư viện lõi và build hệ thống (nếu mới clone hoặc có bản cập nhật mới):
   Dự án này sử dụng kiến trúc phân phối qua file `.whl` thay vì Git submodule. 
   - Đảm bảo các file `.whl` mới nhất (`cubon_robot_base`, `cubon_shared_libs`) từ thư mục release đã được copy đè vào thư mục `dist/` của dự án này.
   - Build lại Docker image để hệ thống cài đặt các gói mới:
   ```bash
   docker compose build
   ```
3. Khởi động hệ thống:
   ```bash
   docker compose up -d
   ```
4. Truy cập vào container:
   ```bash
   docker exec -it vision-inspection bash
   ```
