from sqlalchemy import Integer, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import relationship, mapped_column, Mapped
from typing import TYPE_CHECKING
from app.db.schemas.base import Base

if TYPE_CHECKING:
    from app.db.schemas.users import User
    from app.db.schemas.groups import Group


class Balance(Base):
    __tablename__ = "balances"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    amount: Mapped[Numeric] = mapped_column(Numeric(10, 2))

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["User"] = relationship("User", back_populates="balances")

    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"))
    group: Mapped["Group"] = relationship("Group", back_populates="balances")

    __table_args__ = (UniqueConstraint("user_id", "group_id", name="unique_group_user_balance"),)