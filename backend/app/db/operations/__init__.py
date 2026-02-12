"""
Database Operations layer — thin CRUD/query wrappers around SQLAlchemy ORM.

Each operation class (e.g., UserOperations, GroupOperations) encapsulates SQL queries
and entity validation for a domain model. Services depend on these to fetch/persist data.

Typical flow: API Route -> Service (business logic) -> Operations (DB queries) -> Schema (ORM models)
"""

from .category_operations import CategoryOperations
from .debit_operation import DebitOperations
from .group_operations import GroupOperations
from .transaction_operations import TransactionOperations
from .user_operation import UserOperations
from .settlement_operations import SettlementOperations

__all__ = [
	"CategoryOperations",
	"DebitOperations",
	"GroupOperations",
	"TransactionOperations",
	"UserOperations",
    "SettlementOperations"
]
