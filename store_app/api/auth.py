from sys import prefix

from fastapi import  HTTPException, Depends, APIRouter
from passlib.context import CryptContext
from pydantic.v1 import create_model
from sqlalchemy.util import deprecated

from store_app.db.models import Userprofile
from store_app.db.schema import UserProfileSchema
from store_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


from jose import jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm


pwd_context = CryptContext(schemes=['bcrypt'], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

auth_router = APIRouter(prefix='/auth',tags=['Auth'] )



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_password_hash(password):
    return pwd_context.hash(password)

@auth_router.post('/register',response_model=dict)
async def register(user: UserProfileSchema, db: Session = Depends(get_db)):
    user_db = db.query(Userprofile).filter(Userprofile.username == user.username).first()
    user_email =  db.query(Userprofile).filter(Userprofile.email == user.email).first()
    if user_db:
        raise HTTPException(status_code=400, detail='username бар экен')
    elif  user_email:
        raise HTTPException(status_code=400, detail='email бар экен')
    hash_password = get_password_hash(user.password)
    user_db = Userprofile(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,  # ✅ ВОТ ОНА
        age=user.age,
        phone_number=user.phone_number,
        status=user.status,
        date_registered=user.date_registered,
        password=hash_password
    )

    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return {'message': 'Registered'}
