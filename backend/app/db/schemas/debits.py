from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table, Numeric 
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship , mapped_column , Mapped 
from . import Base , User
from config import engine

class Debit(Base):
    __tablename__ = "debits"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
    transaction_id : Mapped[int] = mapped_column(Integer, ForeignKey('transactions.id'))
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))
    user : Mapped["User"] = relationship("User", back_populates='debits')
    
Base.metadata.create_all(engine)