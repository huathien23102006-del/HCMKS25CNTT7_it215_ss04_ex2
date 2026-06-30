"""
    Phần 1: Phân tích lỗi
    1. Endpoint hiện tại có Path Parameter không?

    Có.

    Dòng:

    @app.get("/orders/status/{status}")

    {status} chính là Path Parameter.

    2. Path Parameter trong bài này là gì?

    Là:

    status

    Nó đại diện cho trạng thái đơn hàng lấy từ URL.

    Ví dụ:

    GET /orders/status/pending

    thì:

    status = "pending"
    3. Khi gọi /orders/status/pending, biến status nhận giá trị gì?

    Nhận:

    status = "pending"

    FastAPI tự lấy giá trị từ URL truyền vào hàm:

    def get_orders_by_status(status: str)
    4. Vì sao API hiện tại trả về sai dữ liệu?

    Vì hàm đang trả về toàn bộ danh sách:

    return orders

    Nó không kiểm tra:

    đơn nào có status = pending
    đơn nào có status = paid
    đơn nào có status = cancelled

    Nên dù URL là:

    /orders/status/pending

    nó vẫn trả:

    [
    pending,
    paid,
    cancelled
    ]
    5. Dòng code khiến API bỏ qua giá trị status?

    Dòng:

    return orders

    Vì nó trả thẳng toàn bộ mảng orders mà không dùng biến:

    status
"""
from fastapi import FastAPI

app = FastAPI()


orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]


@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):

    valid_status = [
        "pending",
        "paid",
        "cancelled"
    ]

    if status not in valid_status:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }


    result = []

    for order in orders:
        if order["status"] == status:
            result.append(order)

    return result