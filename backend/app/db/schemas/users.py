from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.schemas.base import Base

if TYPE_CHECKING:
    from db.schemas.debits import Debit
    from db.schemas.group_membership import GroupMembership
    from db.schemas.transactions import Transaction
    from db.schemas.group_balance import GroupBalance


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    username: Mapped[str] = mapped_column(String(255))
    password: Mapped[str] = mapped_column(Text)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    first_name: Mapped[str] = mapped_column(String(255))
    last_name: Mapped[str] = mapped_column(String(255))

    role_id: Mapped[int] = mapped_column(Integer, ForeignKey("roles.id"))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


    group_memberships: Mapped[list["GroupMembership"]] = relationship(
        "GroupMembership",
        back_populates="user",
        cascade="all, delete-orphan",
    )

 
    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction",
        back_populates="user",
    )


    debits: Mapped[list["Debit"]] = relationship(
        "Debit",
        back_populates="user",
    )

    group_balances: Mapped[list["GroupBalance"]] = relationship(
        "GroupBalance",
        back_populates="user",
        cascade="all, delete-orphan",
    )
