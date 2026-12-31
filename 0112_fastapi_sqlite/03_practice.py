# 03_practice.py - 혼자 해 보기
# 실행: fastapi dev 03_practice.py
# 1월 11일 04_practice.py 의 [1], [2]를 데이터베이스로 바꾼다.
#   [1] GET    /products?max_price=50000   WHERE price <= ?
#   [2] DELETE /products/{product_id}      DELETE FROM product WHERE product_id = ?
#   [3] PUT    /products/{product_id}/price 가격 바꾸기 (도전)

import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="우리 쇼핑몰 API")

DB_PATH = Path(__file__).parent / "shop.db"


def get_conn():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


# [3]에서 받을 값: 새 가격 하나
class PriceIn(BaseModel):
    price: int = Field(gt=0)


# [1] 가격 조건 더하기
# 생각의 흐름
#   1) 함수 매개변수에 max_price: int | None = None 을 더한다 (1월 11일과 같다)
#   2) max_price 가 None 이면 지금처럼 전체를 SELECT 한다
#   3) 아니면 SQL 끝에 WHERE price <= ? 를 붙이고, ? 자리에 (max_price,) 를 넣는다
#      주의: 값이 하나여도 (max_price,) 처럼 쉼표를 찍어야 튜플이 된다
# 확인: /products?max_price=50000  →  기본 티셔츠, 청바지
@app.get("/products")
def list_products():
    con = get_conn()
    rows = con.execute("SELECT * FROM product ORDER BY product_id").fetchall()
    con.close()
    return [dict(r) for r in rows]


@app.get("/products/{product_id}")
def get_product(product_id: int):
    con = get_conn()
    row = con.execute("SELECT * FROM product WHERE product_id = ?", (product_id,)).fetchone()
    con.close()
    if row is None:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return dict(row)


@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    con = get_conn()
    cur = con.execute(
        "INSERT INTO product (category_id, name, price, stock_qty) VALUES (?, ?, ?, ?)",
        (item.category_id, item.name, item.price, item.stock_qty),
    )
    con.commit()
    new_id = cur.lastrowid
    con.close()
    return {"product_id": new_id, **item.model_dump()}


# [2] 상품 지우기
# 생각의 흐름
#   1) 데코레이터는 @app.delete("/products/{product_id}")
#   2) SQL은 DELETE FROM product WHERE product_id = ?
#   3) 지운 뒤에는 꼭 con.commit()
#   4) cur.rowcount 는 방금 지운 줄 수다. 0이면 그런 상품이 없었으므로 404를 돌려준다
#   5) 지웠으면 {"deleted": product_id} 를 돌려준다
# 확인: /docs 에서 상품을 하나 등록하고 그 번호를 두 번 지운다. 처음은 200, 두 번째는 404
# 여기에 함수를 써 보세요



# [3] 가격 바꾸기 (도전)
# PUT /products/{product_id}/price 로 {"price": 21000} 을 보내면 그 상품의 가격을 바꾼다.
# 힌트: 받을 값은 위에 만들어 둔 PriceIn,  SQL은 UPDATE product SET price = ? WHERE product_id = ?
#       없는 번호면 404. 다 바꿨으면 get_product(product_id) 를 돌려주면 바뀐 상품이 보인다.
# 여기에 함수를 써 보세요
