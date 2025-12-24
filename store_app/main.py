from fastapi import FastAPI
import uvicorn
from store_app.api import category, product, rating, auth

store_app = FastAPI()
store_app.include_router(category.category_router)
store_app.include_router(product.product_router)
store_app.include_router(rating.rating_router)
store_app.include_router(auth.auth_router)


if __name__ == '__main__':
    uvicorn.run(store_app, host='127.0.0.1', port=8080)