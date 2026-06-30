from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
# Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
# Vì chưa xác định được vì product_id chưa phải là 1 path paramaters
# Dòng côde sai @app.get("/products/product_id")
# VÌ nó thiếu {} nên chỉ được coi là 1 đường dẫn cố định
# endpoint sửa đúng như bên dưới
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }