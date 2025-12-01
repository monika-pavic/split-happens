from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from db.schemas.base import Base
from db.schemas.association_tables import group_members, transaction_groups

class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, autoincrement="auto")
    title = Column(String(255), nullable=False)
    password = Column(Text, nullable=False)

    group_member = relationship("User", secondary=group_members, back_populates="groups")
    group = relationship("Transaction", secondary=transaction_groups, back_populates="transaction_group")
