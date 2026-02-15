from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

# TYPE_CHECKING: Import only for type hints (not at runtime).
# Avoids circular imports when User references Debit, GroupMembership, Balance, etc.
# These are referenced as strings in relationship definitions at runtime.
if TYPE_CHECKING:
    from app.db.schemas.debits import Debit
    from app.db.schemas.group_membership import GroupMembership
    from app.db.schemas.balance import Balance
    from app.db.schemas.settlement import Settlement
    from app.db.schemas.transactions import Transaction
    from app.db.schemas.roles import Role
from app.db.schemas.base import Base


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    username : Mapped[str]= mapped_column(String(255), unique=True)
    password : Mapped[Text]= mapped_column(Text)
    email : Mapped[str]= mapped_column(String(255), unique=True)
    first_name : Mapped[str] = mapped_column(String(255))
    last_name : Mapped[str] =mapped_column(String(255))
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)

    # One role per user; many users can share the same role
    role_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("roles.id"),
        nullable=False,
    )

    # Debits: shares of expenses this user is responsible for across all transactions
    debits: Mapped[list["Debit"]] = relationship("Debit", back_populates="user")

    # Many-to-many group memberships (user can be member of multiple groups)
    # cascade="all, delete-orphan" ensures memberships are deleted when user is deleted
    group_memberships: Mapped[list["GroupMembership"]] = relationship(
        "GroupMembership",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    role: Mapped["Role"] = relationship("Role", back_populates="users")



    # User's balance in each group (tracks net pay/owe position)
    # One entry per (user, group) pair
    # cascade="all, delete-orphan" ensures balances are deleted when user is deleted
    balances: Mapped[list["Balance"]] = relationship(
        "Balance",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # Transactions created by this user (as payer)
    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction",
        back_populates="user",
    )