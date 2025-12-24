from fastapi import  HTTPException, Depends, APIRouter
from store_app.db.models import Rating
from store_app.db.schema import RatingSchema, RatingOutSchema, RatingCreateSchema
from store_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

rating_router = APIRouter(prefix='/rating', tags=['Rating'])



@rating_router.post('/rating/create/', response_model=dict)
async def rating_create(rating: RatingSchema,  db: Session = Depends(get_db)):
    rating_db = Rating(**rating.dict())
    db.add(rating_db)
    db.commit()
    db.refresh(rating_db)
    return {'message': 'Saved'}

@rating_router.get('/rating', response_model=List[RatingOutSchema])
async def rating_list(db: Session = Depends(get_db)):
    return db.query(Rating).all()

@rating_router.get('/rating/{rating_id}/', response_model=RatingOutSchema)
async def rating_detail(rating_id: int, db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()
    if not rating_db:
        raise HTTPException(status_code=404, detail='Rating not found')
    return rating_db

@rating_router.put('/rating/{rating_id}/', response_model=RatingOutSchema)
async def rating_update(rating_id: int,rating: RatingCreateSchema,
                        db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()
    if not rating_db:
        raise HTTPException(status_code=404, detail='Rating not found')

    for key, value in rating.dict().items():
        setattr(rating_db, key, value)

    db.commit()
    db.refresh(rating_db)
    return rating_db


@rating_router.delete('/rating/{rating_id}/', response_model=dict)
async def rating_delete(
    rating_id: int,
    db: Session = Depends(get_db)
):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()
    if not rating_db:
        raise HTTPException(status_code=404, detail='Rating not found')

    db.delete(rating_db)
    db.commit()
    return {'message': 'Deleted'}