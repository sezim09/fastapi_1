from pydantic import BaseModel,  EmailStr, Field
from typing import Optional
from models import StatusChoices
from datetime import datetime

class UserProfileSchema(BaseModel):
    id: int
    first_name:str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    status: str
    status: StatusChoices
    created_date: datetime

    class Config:
        form_attributes = True

class CategorySchema(BaseModel):
    id: int
    category_name: str

    class Config:
        form_attributes = True

class Product(BaseModel):
    id: int
    product_name: str
    category_id: int
    price: float
    description: str
    date: datetime
    active: bool
    owner_id: int

    class Config:
        form_attributes = True


class Rating(BaseModel):
    id: int
    product_id: int
    user_id: int
    stars: int = Field(None, gt=0, lt=6)
    comment: str

    class Config:
        form_attributes = True




