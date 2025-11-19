from sqlalchemy import Column, DateTime, Integer, String, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from db.config import engine

Base = declarative_base()

group_members = Table('group_members', Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('group_id', Integer, ForeignKey('groups.id'))
)

transaction_groups = Table('transaction_groups', Base.metadata,
    Column('transaction_id', Integer, ForeignKey('transactions.id')),
    Column('group_id', Integer, ForeignKey('groups.id'))
)

class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True, index=True, autoincrement="auto")
    title = Column(String(255), nullable=False)
    password = Column(Text, nullable=False)
    group_member = relationship('User', secondary=group_members, back_populates='groups')
    transaction_group = relationship('Transaction', secondary=transaction_groups, back_populates='group')


Base.metadata.create_all(engine)