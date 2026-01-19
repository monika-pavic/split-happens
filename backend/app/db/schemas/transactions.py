from sqlalchemy import DateTime, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship, mapped_column , Mapped
import db.schemas as schema
from typing import List
from db.schemas.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.schemas.debits import Debit

class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    purpose : Mapped[str] = mapped_column(String(255))
    amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
    date : Mapped[DateTime]= mapped_column(DateTime)
    user_id : Mapped[int]= mapped_column(Integer, ForeignKey('users.id'))
    category_id : Mapped[int]= mapped_column(Integer, ForeignKey('categories.id'))
    group_id = mapped_column(ForeignKey("groups.id"))


    debits: Mapped[List["Debit"]] = relationship(
        "Debit",
        back_populates="transaction",
        cascade="all, delete-orphan",
    )

    user: Mapped["schema.User"] = relationship("User")    

    
    groups : Mapped[list["schema.Group"]] = relationship(
        "Group",
        secondary="transaction_groups",
        back_populates="transaction_group",
    )
