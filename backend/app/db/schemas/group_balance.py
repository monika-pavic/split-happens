from sqlalchemy import Integer, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import relationship, mapped_column, Mapped
import db.schemas as schema
from db.schemas.base import Base


class GroupBalance(Base):
    __tablename__ = "group_balances"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"),index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)

    # Positiv = bekommt Geld
    # Negativ = schuldet Geld
    balance: Mapped[Numeric] = mapped_column(Numeric(10, 2),default=0,nullable=False)
    group: Mapped["schema.Group"] = relationship("Group", back_populates="balances")
    user: Mapped["schema.User"] = relationship("User",back_populates="group_balances")

    __table_args__ = (
        UniqueConstraint(
            "group_id",
            "user_id",
            name="uq_group_user_balance",
        ),
    )
