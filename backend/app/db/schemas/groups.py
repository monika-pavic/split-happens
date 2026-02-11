from __future__ import annotations

from typing import TYPE_CHECKING
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.schemas.group_membership import GroupMembership
from db.schemas.transactions import Transaction
from db.schemas.base import Base

if TYPE_CHECKING:
    from db.schemas.balance import Balance
    from db.schemas.settlement import Settlement


# Import at runtime for SQLAlchemy relationship resolution
# (placed after TYPE_CHECKING to avoid circular imports)
try:
    from db.schemas.balance import Balance as _Balance
    from db.schemas.settlement import Settlement as _Settlement
except ImportError:
    pass


class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    title : Mapped[str]= mapped_column(String(255))

    group_members: Mapped[list[GroupMembership]] = relationship(
        "GroupMembership",
        back_populates="group",
        cascade="all, delete-orphan",
    )
    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction",
        back_populates="group",
    )
    
    balances: Mapped[list["Balance"]] = relationship(
        "Balance",
        back_populates="group",
        cascade="all, delete-orphan",
    )
    
    settlements: Mapped[list["Settlement"]] = relationship(
        "Settlement",
        back_populates="group",
        cascade="all, delete-orphan",
    )