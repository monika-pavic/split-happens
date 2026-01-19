from sqlalchemy import Integer, ForeignKey, Numeric
from sqlalchemy.orm import relationship, mapped_column, Mapped
from typing import TYPE_CHECKING

import db.schemas as schema
from db.schemas.base import Base

if TYPE_CHECKING:
    from db.schemas.transactions import Transaction


class Debit(Base):
    __tablename__ = "debits"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement="auto"
    )

    amount: Mapped[Numeric] = mapped_column(
        Numeric(precision=10, scale=2),
        nullable = False
    )

    transaction_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("transactions.id"),
        nullable = False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable = False
    )

    user: Mapped["schema.User"] = relationship(
        "User",
        back_populates="debits"
    )

    transaction: Mapped["Transaction"] = relationship(
        "Transaction",
        back_populates="debits"
    )





# from sqlalchemy import Integer, ForeignKey, Numeric 
# from sqlalchemy.orm import relationship, mapped_column , Mapped
# import db.schemas as schema
# from db.schemas.base import Base
# from typing import TYPE_CHECKING

# if TYPE_CHECKING:
#     from db.schemas.transactions import Transaction

# class Debit(Base):
#     __tablename__ = "debits"
#     id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
#     amount : Mapped[Numeric] = mapped_column(Numeric(precision=10, scale=2))
#     transaction_id : Mapped[int] = mapped_column(Integer, ForeignKey('transactions.id'))
#     user_id : Mapped[int] = mapped_column(ForeignKey("users.id"))
#     user : Mapped["schema.User"] = relationship("User", back_populates="debits")
    
# transaction: Mapped["Transaction"] = relationship(
#         "Transaction",
#         back_populates="debits"
#     )

# user: Mapped["schema.User"] = relationship("User", back_populates="debits")