from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from app.db.schemas.base import Base

if TYPE_CHECKING:
    from db.schemas.users import User



class Role(Base):
    __tablename__ = "roles"
    id : Mapped[int]=mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    name : Mapped[str]= mapped_column(String(64), unique=True)
    users: Mapped[list["User"]] = relationship("User", back_populates="role")