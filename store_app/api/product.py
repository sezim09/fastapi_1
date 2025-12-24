from fastapi import  HTTPException, Depends, APIRouter
from store_app.db.models import Product
from store_app.db.schema import ProductSchema, ProductOutSchema, ProductCreateSchema
from store_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

product_router = APIRouter(prefix='/product', tags=['Product'])


@product_router.post('/product/create/', response_model=dict)
async def product_create(product: ProductCreateSchema, db: Session = Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return {'message': 'Saved'}

@product_router.get('/product', response_model=List[ProductOutSchema])
async def product_list(db: Session = Depends(get_db)):
    return db.query(Product).all()


@product_router.get('/product/{product_id}/', response_model=ProductOutSchema)
async def predict_detail(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if not product_db:
        raise HTTPException(status_code=404,  detail='Product not found')
    return product_db

@product_router.put('/product/{product_id}/', response_model=ProductOutSchema)
async def product_update(product_id: int, product: ProductCreateSchema,
                         db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if not product_db:
        raise HTTPException(status_code=404, detail='Category not ащгтв')
    for product_key, product_value in product.dict().items():
        setattr(product_db, product_key, product_value)

    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db

@product_router.delete('/product/{product_id}', response_model=dict)
async def product_delete(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if product_db is None:
        raise HTTPException(status_code=404, detail='Category not found')
    db.delete(product_db)
    db.commit()
    return {'message': 'Deleted'}

