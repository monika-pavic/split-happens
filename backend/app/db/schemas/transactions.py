from sqlalchemy import DateTime, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship, mapped_column , Mapped
import db.schemas as schema

from db.schemas.base import Base

debits: Mapped[list["schema.Debit"]] = relationship("Debit", back_populates="transaction")

class Transaction(Base):
    __tablename__ = "transactions"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    purpose : Mapped[str] = mapped_column(String(255))
    amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
    datum : Mapped[DateTime]= mapped_column(DateTime)
    user_id : Mapped[int]= mapped_column(Integer, ForeignKey('users.id'))
    category_id : Mapped[int]= mapped_column(Integer, ForeignKey('categories.id'))

    groups : Mapped[list["schema.Group"]] = relationship(
        "Group",
        secondary="transaction_groups",
        back_populates="transaction_group",
    )
