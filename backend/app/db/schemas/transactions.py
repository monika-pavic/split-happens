from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table, Numeric
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship , mapped_column , Mapped
from . import Base 
from config import engine

class Transaction(Base):
    __tablename__ = "transactions"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    purpose : Mapped[str] = mapped_column(String(255))
    amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
    datum : Mapped[DateTime]= mapped_column(DateTime)
    user_id : Mapped[int]= mapped_column(Integer, ForeignKey('users.id'))
    category_id : Mapped[int]= mapped_column(Integer, ForeignKey('categories.id'))

Base.metadata.create_all(engine)
