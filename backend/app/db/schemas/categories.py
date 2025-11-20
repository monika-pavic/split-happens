from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship , mapped_column , Mapped
from . import Base
from config import engine

class Category(Base):
    __tablename__ = "categories"
    id : Mapped[int]=mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    name : Mapped[str]= mapped_column(String(255))

Base.metadata.create_all(engine)