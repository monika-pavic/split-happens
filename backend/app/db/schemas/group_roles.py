from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from app.db.schemas.base import Base


class GroupRole(Base):
    __tablename__ = "group_roles"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement="auto",
    )
    name: Mapped[str] = mapped_column(String(64), unique=True)
