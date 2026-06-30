from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API quan ly san pham co ban")

# Du lieu mau, luu bang list (khong dung database)
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000},
]


# Pydantic model dung de validate du lieu dau vao khi tao san pham moi
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, description="Ten san pham, khong duoc rong")
    price: float = Field(..., gt=0, description="Gia san pham, phai lon hon 0")


def get_next_id() -> int:
    """
    Sinh id moi cho san pham, dua tren id lon nhat hien co trong list.
    Neu list rong thi tra ve 1.
    """
    if not products:
        return 1
    return max(p["id"] for p in products) + 1


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    """
    API 1: Them san pham moi.
    - name khong duoc rong (Pydantic tu validate, neu sai se tra ve 422)
    - price phai > 0 (Pydantic tu validate, neu sai se tra ve 422)
    - Tao thanh cong tra ve status code 201
    """
    new_product = {
        "id": get_next_id(),
        "name": product.name,
        "price": product.price,
    }
    products.append(new_product)
    return new_product


@app.get("/products")
def get_products():
    """
    API 2: Lay danh sach toan bo san pham.
    """
    return products


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    """
    API 3: Xoa san pham theo id.
    - Neu khong tim thay san pham, tra ve loi 404 voi detail "Product not found".
    - Neu tim thay, xoa khoi list va tra ve thong bao thanh cong.
    """
    for index, p in enumerate(products):
        if p["id"] == product_id:
            removed = products.pop(index)
            return {"message": "Xoa san pham thanh cong", "data": removed}

    raise HTTPException(status_code=404, detail="Product not found")
