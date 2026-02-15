from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.schemas.base import Base

if TYPE_CHECKING:
    from app.db.schemas.group_roles import GroupRole
    from app.db.schemas.groups import Group
    from app.db.schemas.users import User


class GroupMembership(Base):
    __tablename__ = "group_members"

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    
    group_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("groups.id", ondelete="CASCADE"),
        primary_key=True,
    )

    group_role_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("group_roles.id"),
        nullable=False,
        default=2,
    )

    user: Mapped["User"] = relationship("User", back_populates="group_memberships")
    group: Mapped["Group"] = relationship("Group", back_populates="group_members")
    role: Mapped["GroupRole"] = relationship("GroupRole", lazy="joined")