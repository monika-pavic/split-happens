from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.db.schemas.categories import Category
    from app.db.schemas.debits import Debit
    from app.db.schemas.groups import Group
    from app.db.schemas.users import User

from app.db.schemas.base import Base


class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    purpose : Mapped[str] = mapped_column(String(1024))
    amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
    date : Mapped[DateTime]= mapped_column(DateTime)
    user_id : Mapped[int]= mapped_column(Integer, ForeignKey('users.id'))
    category_id : Mapped[int]= mapped_column(Integer, ForeignKey('categories.id'))
    group_id: Mapped[int] = mapped_column(Integer, ForeignKey('groups.id'))

    user: Mapped["User"] = relationship(
        "User",
        foreign_keys=[user_id],
        back_populates="transactions",
    )

    category: Mapped["Category"] = relationship(
        "Category",
        foreign_keys=[category_id],
    )

    debits: Mapped[list["Debit"]] = relationship(
        "Debit",
        back_populates="transaction",
        cascade="all, delete-orphan",
    )

    group: Mapped["Group"] = relationship(
        "Group",
        back_populates="transactions",
        foreign_keys=[group_id],
    )

    @property
    def participants(self):
        return [d.user for d in self.debits]