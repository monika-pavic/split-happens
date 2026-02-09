from __future__ import annotations
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.schemas.group_membership import GroupMembership
from db.schemas.transactions import Transaction
from db.schemas.base import Base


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

    @property
    def group_balances(self):
        # Placeholder: balances are currently not persisted as a DB entity.
        return []