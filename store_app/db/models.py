from store_app.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (String, Integer, DateTime,
                        Enum, ForeignKey, DECIMAL,
                        Text, Boolean)
from datetime import datetime
from typing import Optional, List
from enum import Enum as PyEnum
from passlib.hash import bcrypt


class StatusChoices(str, PyEnum):
    gold = 'gold'
    silver = 'silver'
    bronze = 'bronze'
    simple = 'simple'

class Userprofile(Base):
    __tablename__ = 'userprofile'
    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] =mapped_column(String, unique=True)
    age: Mapped[int] = mapped_column(Integer)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    date_registered: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    password: Mapped[str] = mapped_column(String, nullable=False)
    status:  Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.simple)
    owner_product: Mapped[List['Product']] = relationship('Product', back_populates='owner',
                                                          cascade='all, delete-orphan')
    author_rating: Mapped[List['Rating']] = relationship('Rating', back_populates='author',
                                                         cascade='all, delete-orphan')

    def set_password(self, password: str):
        self.password = bcrypt.hash(password)




class Category(Base):
    __tablename__ = 'category'
    id: Mapped[int] =  mapped_column(Integer, autoincrement=True, primary_key=True)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)
    product_category: Mapped[List['Product']] = relationship('Product', back_populates='category',
                                                             cascade='all, delete-orphan')

class Product(Base):
    __tablename__ = 'product'
    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    product_name: Mapped[str] = mapped_column(String(32))
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    category: Mapped[Category] = relationship(Category, back_populates='product_category')
    price: Mapped[float] = mapped_column(DECIMAL(10, 2))
    description: Mapped[str] = mapped_column(Text)
    date:  Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    active:Mapped[bool] = mapped_column(Boolean, default=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    owner: Mapped[Userprofile] = relationship(Userprofile, back_populates='owner_product')
    product_rating: Mapped[List['Rating']] = relationship('Rating', back_populates='product',
                                                             cascade='all, delete-orphan')

class Rating(Base):
    __tablename__ = 'rating'
    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    author: Mapped[Userprofile] = relationship(Userprofile, back_populates='author_rating')
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped[Product] = relationship(Product, back_populates='product_rating')
    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)





