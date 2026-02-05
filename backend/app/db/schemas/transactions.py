from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship, mapped_column , Mapped
import db.schemas as schema

from db.schemas.base import Base


class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    purpose : Mapped[str] = mapped_column(String(255))
    amount : Mapped[Decimal] = mapped_column(Numeric(precision=10, scale=2))
    date : Mapped[datetime]= mapped_column(DateTime)
    user_id : Mapped[int]= mapped_column(Integer, ForeignKey('users.id'))
    category_id : Mapped[int]= mapped_column(Integer, ForeignKey('categories.id'))

    user: Mapped["schema.User"] = relationship("User")
    category: Mapped["schema.Category"] = relationship("Category")
    debits: Mapped[list["schema.Debit"]] = relationship(
        "Debit",
        back_populates="transaction",
        cascade="all, delete-orphan",
    )

    groups : Mapped[list["schema.Group"]] = relationship(
        "Group",
        secondary="transaction_groups",
        back_populates="transaction_group",
    )
