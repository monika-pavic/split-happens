from sqlalchemy import Integer, ForeignKey, Numeric, DateTime
from sqlalchemy.orm import relationship, mapped_column, Mapped
import db.schemas as schema
from db.schemas.base import Base


class Settlement(Base):
    __tablename__ = "settlements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    amount: Mapped[Numeric] = mapped_column(Numeric(10, 2))
    date: Mapped[DateTime] = mapped_column(DateTime)

    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"))
    group: Mapped["schema.Group"] = relationship("Group",back_populates="settlements",)

    from_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    to_user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
