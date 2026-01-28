from sqlalchemy import Integer, String, Text , ForeignKey, Boolean
from sqlalchemy.orm import relationship, mapped_column , Mapped
import db.schemas as schema
from db.schemas.base import Base


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement="auto")
    username : Mapped[str]= mapped_column(String(255), unique=True)
    password : Mapped[Text]= mapped_column(Text)
    email : Mapped[str]= mapped_column(String(255), unique=True)
    first_name : Mapped[str] = mapped_column(String(255))
    last_name : Mapped[str] =mapped_column(String(255))
    debits : Mapped[list["schema.Debit"]] = relationship("Debit", back_populates="user")
    role_id : Mapped[int]= mapped_column(Integer, ForeignKey('roles.id'))
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)

    groups = relationship(
        "Group",
        secondary="group_members",
        back_populates="group_members",
    )

    admin_groups = relationship(
        "Group",
        secondary="group_admins",
        back_populates="group_admins",
    )