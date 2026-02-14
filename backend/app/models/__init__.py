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
from .token_model import BearerToken, TokenPayload, TokenData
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
	"TokenData",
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

# ==================== PYDANTIC FORWARD REFERENCE RESOLUTION ====================
# Pydantic v2 requires explicit model_rebuild() when models reference other models via
# string forward-references (used with TYPE_CHECKING). This resolves those forward refs
# so FastAPI's OpenAPI schema generation doesn't fail with "not fully defined" errors.
# Without this, endpoints returning these models would cause 500 errors during schema generation.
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

# Fallback: Attempt to rebuild ALL Pydantic models in this module.
# This catches any models that may have forward references but weren't explicitly
# rebuilt above. Useful when new models are added without explicit rebuild calls.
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
