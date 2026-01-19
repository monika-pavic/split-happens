from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import relationship , mapped_column , Mapped
import db.schemas as schema
from db.schemas.base import Base



class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    title : Mapped[str]= mapped_column(String(255))
    password : Mapped[Text] = mapped_column(Text)
    group_members : Mapped[list['schema.User']] = relationship('User', secondary='group_members', back_populates='groups')
    transaction_group : Mapped[list['schema.Transaction']] = relationship('Transaction', secondary='transaction_groups', back_populates='groups')
    group_admins : Mapped[list["schema.User"]] = relationship("User", secondary="group_admins", back_populates="admin_groups")