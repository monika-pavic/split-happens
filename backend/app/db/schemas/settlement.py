from __future__ import annotations

from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Boolean, ForeignKey, Integer, Numeric, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.db.schemas.groups import Group
    from app.db.schemas.users import User

from app.db.schemas.base import Base


class Settlement(Base):
    """
    Represents a settlement payment between two users in a group.
    Used for tracking who owes money to whom and payment status.
    """
    __tablename__ = "settlements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    amount: Mapped[Numeric] = mapped_column(Numeric(10, 2), nullable=False)
    date_created: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    date_paid: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    is_paid: Mapped[bool] = mapped_column(Boolean, default=False)

    # Foreign keys
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"), nullable=False)
    payer_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    receiver_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    # Relationships
    # Direct relationship to group: one settlement belongs to one group
    group: Mapped["Group"] = relationship(
        "Group",
        back_populates="settlements",
        foreign_keys=[group_id],
    )

    # Payer relationship: who owes money (negative balance holder)
    # backref="settlements_as_payer" creates reverse link on User for all settlements where this user is payer
    # Separate from receiver relationship using backref to avoid ambiguous join conditions
    payer: Mapped["User"] = relationship(
        "User",
        foreign_keys=[payer_id],
        backref="settlements_as_payer",
    )

    # Receiver relationship: who receives money (positive balance holder)
    # backref="settlements_as_receiver" creates reverse link on User for all settlements where this user is receiver
    receiver: Mapped["User"] = relationship(
        "User",
        foreign_keys=[receiver_id],
        backref="settlements_as_receiver",
    )

    def __repr__(self) -> str:
        return f"<Settlement(id={self.id}, payer_id={self.payer_id}, receiver_id={self.receiver_id}, amount={self.amount}, is_paid={self.is_paid})>"
