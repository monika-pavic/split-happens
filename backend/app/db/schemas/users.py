from sqlalchemy import Integer, String, Text 
from sqlalchemy.orm import relationship, mapped_column , Mapped
import db.schemas as schema
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from db.schemas.base import Base


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    username : Mapped[str]= mapped_column(String(255), unique=True)
    password : Mapped[Text]= mapped_column(Text)
    email : Mapped[str]= mapped_column(String(255), unique=True)
    first_name : Mapped[str] = mapped_column(String(255))
    last_name : Mapped[str] =mapped_column(String(255))
    debit : Mapped[list["schema.Debit"]] = relationship("Debit", back_populates='users')
