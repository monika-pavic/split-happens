from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column , Mapped
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from db.schemas.base import Base


class Category(Base):
    __tablename__ = "categories"
    id : Mapped[int]=mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    name : Mapped[str]= mapped_column(String(255))
