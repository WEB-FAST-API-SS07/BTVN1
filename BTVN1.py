from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# Giả lập dữ liệu dạng Dict để tra cứu O(1)
orders_db = {
    1: {"code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

@app.get("/orders/{order_id}/payment")
def get_payment_info(order_id: int):
    try:
        # Kiểm tra sự tồn tại của đơn hàng
        if order_id not in orders_db:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại."
            )
        
        return {"data": orders_db[order_id]}

    except HTTPException as he:
        # Re-raise lại lỗi đã định nghĩa từ trước
        raise he
    except Exception:
        # Chặn đứng Stack Trace, trả về thông báo thân thiện
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Đã có lỗi hệ thống xảy ra, vui lòng thử lại sau."
        )