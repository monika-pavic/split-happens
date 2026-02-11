from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
if TYPE_CHECKING:
    from db.schemas.debits import Debit
    from db.schemas.group_membership import GroupMembership
    from db.schemas.balance import Balance
    from db.schemas.settlement import Settlement
    from db.schemas.transactions import Transaction
from db.schemas.base import Base


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    username : Mapped[str]= mapped_column(String(255), unique=True)
    password : Mapped[Text]= mapped_column(Text)
    email : Mapped[str]= mapped_column(String(255), unique=True)
    first_name : Mapped[str] = mapped_column(String(255))
    last_name : Mapped[str] =mapped_column(String(255))
    debits: Mapped[list["Debit"]] = relationship("Debit", back_populates="user")
    role_id : Mapped[int]= mapped_column(Integer, ForeignKey('roles.id'))
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)

    group_memberships: Mapped[list["GroupMembership"]] = relationship(
        "GroupMembership",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    balances: Mapped[list["Balance"]] = relationship(
        "Balance",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction",
        back_populates="user",
    )