from sqlalchemy import Integer, String, Text 
from sqlalchemy.orm import relationship, mapped_column , Mapped
from backend.app.db.schemas.groups import group_members
from backend.app.db.schemas.groups import Group
from . import Base , Debit
from config import engine

class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    username : Mapped[str]= mapped_column(String(255), unique=True)
    password : Mapped[Text]= mapped_column(Text)
    email : Mapped[str]= mapped_column(String(255), unique=True)
    first_name : Mapped[str] = mapped_column(String(255))
    last_name : Mapped[str] =mapped_column(String(255))
    debit : Mapped[list["Debit"]] = relationship("Debit", back_populates='users')
    groups: Mapped[list["Group"]] = relationship("Group", secondary=group_members, back_populates="members")

Base.metadata.create_all(engine)