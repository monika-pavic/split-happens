from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table, Numeric
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from db.schemas.base import Base



class Debit(Base):
    __tablename__ = "debits"
    id = Column(Integer, primary_key=True, index=True, autoincrement="auto")
    amount = Column(Numeric(precision=10, scale=2), nullable=False)
    transaction_id = Column(Integer, ForeignKey('transactions.id'))

