"""
Module for all SQLAlchemy ORM schema definitions.

Import order matters: BASE table definitions first, then tables with foreign keys to them.
This prevents SQLAlchemy mapper errors at initialization.

Dependency graph (simplified):
- Base classes: Role, Category
- Main entities: User, Group
- Join tables (FKs to mains): GroupMembership, GroupRole
- Detail tables (FKs to mains): Transaction, Balance, Settlement, Debit
"""

from .roles import Role
from .group_roles import GroupRole  
from .users import User
from .categories import Category
from .debits import Debit 
from .group_membership import GroupMembership
from .transactions import Transaction 
from .balance import Balance
from .settlement import Settlement
from .groups import Group