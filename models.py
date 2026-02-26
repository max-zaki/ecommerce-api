from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Table, Column, Integer, ForeignKey, String, Float, DateTime, UniqueConstraint
from typing import List

class Base(DeclarativeBase):
    pass

# Association table (many-to-many):
order_product = Table(
    "order_product",
    Base.metadata,
    Column("order_id", Integer, ForeignKey("orders.id"), primary_key=True),
    Column("product_id", Integer, ForeignKey("products.id"), primary_key=True),
    UniqueConstraint("order_id", "product_id", name="uq_order_product")
)

# User model (one-to-many):
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    address: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)

    # Relationship: single user to many orders:
    orders: Mapped[List["Order"]] = relationship(back_populates="user", cascade="all, delete-orphan")

# Product model:
class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(150), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)

    # Relationship: many-to-many:
    orders: Mapped[List["Order"]] = relationship(back_populates="products", secondary=order_product)

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    # Relationships: many-to-many:
    user: Mapped["User"] = relationship(back_populates="orders")
    products: Mapped[List["Product"]] = relationship(secondary=order_product, back_populates="orders")
