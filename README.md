# API quản lý sản phẩm cơ bản

## Cài đặt & chạy

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Truy cập tài liệu API tự động tại: `http://127.0.0.1:8000/docs`

## Danh sách API

| API | Method | Endpoint | Mô tả |
|---|---|---|---|
| Tạo sản phẩm | POST | `/products` | Thêm sản phẩm mới, trả về `201` |
| Danh sách | GET | `/products` | Lấy toàn bộ danh sách sản phẩm |
| Xóa sản phẩm | DELETE | `/products/{product_id}` | Xóa theo `id`, trả `404` nếu không tồn tại |

## Validate dữ liệu khi tạo sản phẩm

- `name`: không được rỗng (`min_length=1`).
- `price`: phải lớn hơn 0 (`gt=0`).
- Nếu vi phạm, FastAPI/Pydantic tự động trả về lỗi `422 Unprocessable Entity` kèm chi tiết trường nào sai.

## Kết quả test (6 test case bắt buộc)

| STT | Chức năng | Input | Kết quả thực tế |
|---|---|---|---|
| 1 | Create | `name="Monitor", price=2500000` | `201 Created` |
| 2 | Create | `name=""` | `422` (báo lỗi) |
| 3 | Create | `price=-1000` | `422` (báo lỗi) |
| 4 | Read | `GET /products` | `200`, trả về list |
| 5 | Delete | `DELETE /products/1` | `200`, xóa thành công |
| 6 | Delete | `DELETE /products/999` | `404`, `{"detail": "Product not found"}` |
