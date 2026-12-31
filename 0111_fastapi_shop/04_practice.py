# 04_practice.py - 혼자 해 보기
# 실행: fastapi dev 04_practice.py
# 03_add_product.py 에 주소 세 개를 더한다.
#   [1] GET    /products?max_price=50000   가격이 그 값 이하인 상품만
#   [2] DELETE /products/{product_id}      상품 지우기, 없으면 404
#   [3] GET    /categories                 카테고리 목록 (도전)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="우리 쇼핑몰 API")

products = [
    {"product_id": 1, "category_id": 2, "name": "기본 티셔츠", "price": 19000, "stock_qty": 100},
    {"product_id": 2, "category_id": 3, "name": "청바지", "price": 49000, "stock_qty": 50},
    {"product_id": 3, "category_id": 2, "name": "후드 집업", "price": 59000, "stock_qty": 30},
]

# [3]에서 쓸 카테고리. parent_id가 None이면 맨 위 카테고리다. (1/6 자기 자신을 참조하는 관계)
categories = [
    {"category_id": 1, "parent_id": None, "name": "의류"},
    {"category_id": 2, "parent_id": 1, "name": "상의"},
    {"category_id": 3, "parent_id": 1, "name": "하의"},
]


class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


# [1] 상품 목록에 가격 조건 더하기
# 생각의 흐름
#   1) 함수 매개변수에 max_price 를 더한다. 주소의 {} 에 없는 이름이라 ? 뒤의 값(쿼리 매개변수)이 된다.
#   2) 안 보내도 되게 하려면 자료형을 int | None 으로, 기본값을 None 으로 둔다.
#   3) max_price 가 None 이면 전체 목록을 돌려준다.
#   4) 아니면 가격(p["price"])이 max_price 이하인 상품만 골라 리스트로 돌려준다.
#      힌트: [p for p in products if 조건]
# 확인: /products?max_price=50000  →  기본 티셔츠, 청바지 두 개
@app.get("/products")
def list_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["product_id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="그런 상품이 없습니다")


@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    new_id = max((p["product_id"] for p in products), default=0) + 1
    new_product = {"product_id": new_id, **item.model_dump()}
    products.append(new_product)
    return new_product


# [2] 상품 지우기
# 생각의 흐름
#   1) 데코레이터는 @app.delete("/products/{product_id}") 를 쓴다.
#   2) 찾는 방법은 위의 get_product 와 같다. for 로 하나씩 보며 번호를 비교한다.
#   3) 찾으면 products.remove(p) 로 리스트에서 빼고 {"deleted": p} 를 돌려준다.
#   4) 끝까지 못 찾으면 HTTPException 으로 404 를 돌려준다.
# 확인: /docs 에서 DELETE /products/2 를 두 번 실행한다. 처음은 200, 두 번째는 404
# 여기에 함수를 써 보세요



# [3] 카테고리 목록 (도전)
# GET /categories 를 열면 위의 categories 리스트를 그대로 돌려준다.
# 더 해 볼 사람: /categories/2/products 를 열면 카테고리 2(상의)의 상품만 돌려주게 만들어 본다.
# 여기에 함수를 써 보세요
