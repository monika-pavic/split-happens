from __future__ import annotations

from typing import TYPE_CHECKING
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.schemas.base import Base

# TYPE_CHECKING: Import only for type hints (not at runtime).
# Avoids circular import issues between Group, Balance, Settlement, etc.
# At runtime, these are referenced as strings ("Balance") in relationship definitions.
if TYPE_CHECKING:
    from app.db.schemas.balance import Balance
    from app.db.schemas.settlement import Settlement
    from app.db.schemas.transactions import Transaction
    from app.db.schemas.group_membership import GroupMembership


class Group(Base):
    __tablename__ = "groups"
    id : Mapped[int]= mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    title : Mapped[str]= mapped_column(String(255))

    # Relationship to group members (many-to-many via GroupMembership join table)
    # cascade="all, delete-orphan" ensures orphaned memberships are deleted when group is deleted
    group_members: Mapped[list["GroupMembership"]] = relationship(
        "GroupMembership",
        back_populates="group",
        cascade="all, delete-orphan",
    )

    # Relationship to all transactions in this group
    # One group can have many transactions; each transaction belongs to exactly one group
    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction",
        back_populates="group",
    )

    # Relationship to all balances in this group
    # Tracks how much each user has paid/owes within this group
    # cascade="all, delete-orphan" ensures balances are deleted when group is deleted
    balances: Mapped[list["Balance"]] = relationship(
        "Balance",
        back_populates="group",
        cascade="all, delete-orphan",
    )

    # Relationship to all settlements (payment transfers) in this group
    # Calculated from balances to minimize cash flow between members
    # cascade="all, delete-orphan" ensures settlements are deleted when group is deleted
    settlements: Mapped[list["Settlement"]] = relationship(
        "Settlement",
        back_populates="group",
        cascade="all, delete-orphan",
    )