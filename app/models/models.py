from app.database import Base
from sqlalchemy import Column, Integer, String, Float


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, index=True)
    password = Column(String, index=True)


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(Integer, index=True)
    price = Column(Float, index=True)
    description = Column(String, index=True)
