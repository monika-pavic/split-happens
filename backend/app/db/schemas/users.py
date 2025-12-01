from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from db.schemas.base import Base
from db.schemas.association_tables import group_members

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement="auto")
    username = Column(String(255), unique=True, nullable=False)
    password = Column(Text, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    first_name = Column(String(255))
    last_name = Column(String(255))

    groups = relationship("Group", secondary=group_members, back_populates="group_member")


