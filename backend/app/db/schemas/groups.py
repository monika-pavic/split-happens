from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship , mapped_column , Mapped
from db.schemas.base import Base


class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    title : Mapped[str]= mapped_column(String(255))
    password : Mapped[Text] = mapped_column(Text)
    group_members : Mapped[list['User']] = relationship('User', secondary='group_members', back_populates='groups')
    transaction_group : Mapped[list['Transaction']] = relationship('Transaction', secondary='transaction_groups', back_populates='groups')
