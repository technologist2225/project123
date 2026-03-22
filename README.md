# To-Do List API (Flask)

Mini project capstone Backend API sử dụng Flask, tuân thủ kiến trúc MVC cơ bản
và RESTful API.

## Hướng dẫn chạy nhanh

1. Cài đặt thư viện: pip install -r requirements.txt

2. Khởi chạy server: python run.py

Server sẽ chạy tại: http://127.0.0.1:5000

## Danh sách API

- `GET /tasks` : Lấy danh sách công việc
- `POST /tasks` : Tạo mới (Cần gửi JSON: `{"title": "Tên công việc"}`)
- `PATCH /tasks/<id>` : Sửa trạng thái (Cần gửi JSON: `{"is_completed": true}`)
- `DELETE /tasks/<id>` : Xóa công việc

## Thành viên

- Đinh Tấn Khoa
- Nguyễn Lê Anh Hoàng
