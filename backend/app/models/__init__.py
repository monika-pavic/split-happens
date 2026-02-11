from .user_model import UserCreate, UserReference, UserResponse, UserUpdate
from .transaction_model import (
	TransactionBase,
	TransactionCreate,
	TransactionDelete,
	TransactionResponse,
	TransactionUpdate,
)
from .group_model import (
	GroupBase,
	GroupCreate,
	GroupMember,
	GroupReference,
	GroupResponse,
	GroupUpdate,
)
from .balance_model import BalanceBase, BalanceReference, BalanceResponse
from .settlement_model import SettlementBase, SettlementCreate, SettlementDetailResponse, SettlementListItem, SettlementReference, SettlementResponse
from .category_model import CategoryBase, CategoryResponse
from .token_model import BearerToken, TokenPayload
from .debit_model import (
	DebitBase,
	DebitCreate,
	DebitReference,
)

__all__ = [
	# Users
	"UserCreate",
	"UserUpdate",
	"UserResponse",
	"UserReference",
	# Transactions
	"TransactionBase",
	"TransactionCreate",
	"TransactionUpdate",
	"TransactionResponse",
	"TransactionDelete",
	# Groups
	"GroupBase",
	"GroupCreate",
	"GroupUpdate",
	"GroupResponse",
	"GroupMember",
	"GroupReference",
	# Balances
	"BalanceBase",
	"BalanceResponse",
	"BalanceReference",
	# Settlements
	"SettlementBase",
	"SettlementCreate",
	"SettlementResponse",
	# Categories
	"CategoryBase",
	"CategoryResponse",
	# Tokens
	"BearerToken",
	"TokenPayload",
	# Debits
	"DebitBase",
	"DebitReference",
	"DebitCreate",
]

# Fix forward references by rebuilding with proper namespace
_namespace = {
	"UserReference": UserReference,
	"BalanceReference": BalanceReference,
	"GroupReference": GroupReference,
}

try:
	GroupResponse.model_rebuild()
	BalanceResponse.model_rebuild()
	BalanceReference.model_rebuild()
	GroupMember.model_rebuild()
	# Ensure settlement models referencing GroupReference/UserReference are rebuilt
	SettlementResponse.model_rebuild()
	SettlementListItem.model_rebuild()
	SettlementDetailResponse.model_rebuild()
	SettlementReference.model_rebuild()
except Exception:
	pass  # Models will be rebuilt on first use if needed

# As a fallback, attempt to rebuild any Pydantic BaseModel subclasses
try:
	from pydantic import BaseModel
	for _name, _obj in list(globals().items()):
		if isinstance(_obj, type) and issubclass(_obj, BaseModel):
			try:
				_obj.model_rebuild()
			except Exception:
				pass
except Exception:
	pass
