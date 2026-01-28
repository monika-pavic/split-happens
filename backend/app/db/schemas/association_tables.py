from sqlalchemy import Table, Column, Integer, ForeignKey
from db.schemas.base import Base

group_members = Table(
    "group_members",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("group_id", Integer, ForeignKey("groups.id")),
)

transaction_groups = Table(
    "transaction_groups",
    Base.metadata,
    Column("transaction_id", Integer, ForeignKey("transactions.id")),
    Column("group_id", Integer, ForeignKey("groups.id")),
)

group_admins = Table(
    "group_admins",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("group_id", Integer, ForeignKey("groups.id")),
)