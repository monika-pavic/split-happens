from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship , mapped_column , Mapped
from . import Base , User , Transaction
from config import engine

group_members = Table('group_members', Base.metadata,
    mapped_column('user_id', Integer, ForeignKey('users.id')),
    mapped_column('group_id', Integer, ForeignKey('groups.id'))
)

transaction_groups = Table('transaction_groups', Base.metadata,
    mapped_column('transaction_id', Integer, ForeignKey('transactions.id')),
    mapped_column('group_id', Integer, ForeignKey('groups.id'))
)

class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    title : Mapped[str]= mapped_column(String(255))
    password : Mapped[Text] = mapped_column(Text)
    group_members : Mapped[list["User"]] = relationship('User', secondary=group_members, back_populates='groups')
    transaction_group : Mapped[list["Transaction"]] = relationship('Transaction', secondary=transaction_groups, back_populates='groups')

Base.metadata.create_all(engine)