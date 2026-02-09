from __future__ import annotations
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.schemas.group_balance import GroupBalance
from db.schemas.group_membership import GroupMembership
from db.schemas.transactions import Transaction
from db.schemas.base import Base


class Group(Base):
    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True,index=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255))

    # Mitglieder der Gruppe
    group_members: Mapped[list[GroupMembership]] = relationship("GroupMembership",back_populates="group", cascade="all, delete-orphan",)

    # Transaktionen der Gruppe
    transactions: Mapped[list["Transaction"]] = relationship("Transaction", back_populates="group")

    # Persistente Balances pro User in dieser Gruppe
    balances: Mapped[list["GroupBalance"]] = relationship("GroupBalance", back_populates="group", cascade="all, delete-orphan")
