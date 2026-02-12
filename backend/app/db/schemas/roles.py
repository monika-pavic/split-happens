from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column , Mapped

from app.db.schemas.base import Base


class Role(Base):
    __tablename__ = "roles"
    id : Mapped[int]=mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    name : Mapped[str]= mapped_column(String(64), unique=True)