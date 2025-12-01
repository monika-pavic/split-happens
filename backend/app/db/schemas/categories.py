from sqlalchemy import Column, DateTime, Integer, String
from db.schemas.base import Base



class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True, autoincrement="auto")
    name = Column(String(255), nullable=False)
