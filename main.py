from fastapi import FastAPI, HTTPException, Depends
from models import Category
from schema import CategorySchema
from database import SessionLocal
from sqlalchemy.orm import Session
import uvicorn

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

store_app = FastAPI()

@store_app.post('/create/', response_model=CategorySchema)
async def create_category(category: CategorySchema,  db:Session = Depends(get_db)):
    category_db = Category(category_name = category.category_name)
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@store_app.get('/', response_model=list[CategorySchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()

@store_app.get('/{category_id}/')
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id==category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Категория жок')
    return category_db

@store_app.put('/{category_id}/')
async def update_category(category: CategorySchema, category_id: int,
                          db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Категория жрк')
    category_db.category_name = category.category_name
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return {'message': 'Updates'}

@store_app.delete('/{category_id}/')
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if category_db is None:
        raise HTTPException(status_code=404, detail='Категория не найдена')
    db.delete(category_db)
    db.commit()
    return {'message': 'Deleted'}

if __name__ == '__main__':
    uvicorn.run(store_app, host='127.0.0.1', port=8080)