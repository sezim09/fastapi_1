from pydantic import BaseModel,  EmailStr
from typing import Optional
from store_app.db.models import StatusChoices
from datetime import datetime

class UserProfileSchema(BaseModel):
    first_name:str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    status: str
    status: StatusChoices
    date_registered: datetime
    password: str

    class Config:
        form_attributes = True

class CategorySchema(BaseModel):
    id: int
    category_name: str

    class Config:
        form_attributes = True

class ProductSchema(BaseModel):
    product_name: str
    category_id: int
    price: float
    description: str
    date: datetime
    active: bool
    owner_id: int

    class Config:
        form_attributes = True

class ProductOutSchema(BaseModel):
    id:int
    product_name: str
    category_id: int
    price: float
    description: str
    date: datetime
    active: bool
    owner_id: int

    class Config:
        form_attributes = True

class ProductCreateSchema(BaseModel):
    product_name: str
    category_id: int
    price: float
    description: str
    active: bool
    owner_id: int

    class Config:
        form_attributes = True



class RatingSchema(BaseModel):
    product_id: int
    author_id: int
    rating: int
    text: Optional[str]
    created_date: datetime

    class Config:
        from_attributes = True


class RatingOutSchema(BaseModel):
    id: int
    product_id: int
    author_id: int
    rating: int
    text: Optional[str]
    created_date: datetime

    class Config:
        from_attributes = True


class RatingCreateSchema(BaseModel):
    product_id: int
    author_id: int
    rating: int
    text: Optional[str]
    created_date: datetime

    class Config:
        from_attributes = True



