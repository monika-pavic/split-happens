from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import relationship , mapped_column , Mapped
from db.schemas.users import User
from db.schemas.transactions import Transaction
from db.schemas.base import Base



class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    title : Mapped[str]= mapped_column(String(255))
    password : Mapped[str] = mapped_column(Text)
    group_members : Mapped[list['User']] = relationship('User', secondary='group_members', back_populates='groups')
    transaction_group : Mapped[list['Transaction']] = relationship('Transaction', secondary='transaction_groups', back_populates='groups')
    group_admins : Mapped[list["User"]] = relationship("User", secondary="group_admins", back_populates="admin_groups")