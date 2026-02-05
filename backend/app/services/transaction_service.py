from sqlalchemy.orm import Session
from db.operations import TransactionOperations
from models import (
    TransactionResponse,
    TransactionCreate,
    TransactionUpdate,
    InternalTransaction,
    InternalTransactionCreate,
    InternalTransactionUpdate,
    InternalUserRef,
    InternalCategory,
    InternalGroupRef,
    UserResponse,
    CategoryResponse,
    GroupResponse,
    DebitResponse,
)
from models.custom_types import UserRole, to_public_user_role
from exceptions import FailedToGetTransactionsException , DatabaseOperationException, TransactionNotFoundException

class TransactionService:
    def __init__(self, db: Session, transaction_operations=TransactionOperations):
        self.db = db
        self.transaction_operations = transaction_operations

    def _to_internal_create(self, dto: TransactionCreate) -> InternalTransactionCreate:
        return InternalTransactionCreate(
            purpose=dto.purpose,
            amount=dto.amount,
            date=dto.date,
            payer=InternalUserRef(id=dto.user_id),
            category=InternalCategory(name = dto.category),
            group=InternalGroupRef(id=dto.group_id),
        )

    def _to_internal_update(self, dto: TransactionUpdate) -> InternalTransactionUpdate:
        return InternalTransactionUpdate(
            purpose=dto.purpose,
            amount=dto.amount,
            date=dto.date,
            payer=InternalUserRef(id=dto.user_id) if dto.user_id is not None else None,
            category=InternalCategory(name=dto.category) if dto.category is not None else None,
        )

    def _internal_to_response(self, internal: InternalTransaction) -> TransactionResponse:
        assert internal.payer.username is not None
        assert internal.payer.email is not None
        assert internal.payer.firstname is not None
        assert internal.payer.lastname is not None

        return TransactionResponse(
            id=internal.id,
            purpose=internal.purpose,
            amount=internal.amount,
            date=internal.date,
            payer=UserResponse(
                id=internal.payer.id,
                username=internal.payer.username,
                email=internal.payer.email,
                firstname=internal.payer.firstname,
                lastname=internal.payer.lastname,
                role=to_public_user_role(internal.payer.role_id),
            ),
            category=CategoryResponse(name=internal.category.name),
            group=GroupResponse(id=internal.group.id, title=(internal.group.title or ""), password="", group_members=[], userbalance=0.0),
            debits=[
                DebitResponse(
                    id=d.id,
                    amount=d.amount,
                    transaction_id=internal.id,
                    user=UserResponse(
                        id=d.user.id,
                        username=(d.user.username or ""),
                        email=(d.user.email if d.user.email is not None else internal.payer.email),
                        firstname=(d.user.firstname or ""),
                        lastname=(d.user.lastname or ""),
                        role=(
                            to_public_user_role(
                                getattr(d.user, "role_id", None)
                                if isinstance(getattr(d.user, "role_id", None), UserRole)
                                else None
                            )
                        ),
                    ),
                )
                for d in internal.debits
            ],
        )


    def get_all_transactions(self) -> list[TransactionResponse]:
        try:
            txs: list[InternalTransaction] = self.transaction_operations.get_all_transactions(self.db)
            return [self._internal_to_response(t) for t in txs]
        except Exception as e:
            raise FailedToGetTransactionsException("Failed to retrieve transactions") from e
        

    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse | None:
        tx = self.transaction_operations.get_transaction_by_id(self.db, transaction_id)
        return self._internal_to_response(tx) if tx else None
    


    def create_transaction(self,transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            internal_create = self._to_internal_create(transaction_data)
            created: InternalTransaction = self.transaction_operations.create_transaction(
                self.db, internal_create
            )
            return self._internal_to_response(created)
        except Exception as e:
            raise DatabaseOperationException("Failed to create transaction") from e
        

    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> TransactionResponse:
        internal_update = self._to_internal_update(transaction_data)
        transaction = self.transaction_operations.update_transaction(
            self.db, transaction_id, internal_update
        )
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")

        return self._internal_to_response(transaction)


    def delete_transaction(self, transaction_id: int) -> None:
        deleted = self.transaction_operations.delete_transaction(self.db,transaction_id)

        if not deleted:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")