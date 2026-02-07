from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from db.schemas.transactions import Transaction
from db.schemas.groups import Group
<<<<<<< HEAD
from models.transaction_model import TransactionCreate, TransactionUpdate, TransactionResponse
=======
from db.schemas.debits import Debit
from models import InternalTransaction, InternalTransactionCreate, InternalTransactionUpdate
from models import InternalUserRef, InternalGroupRef
from models.category_model import InternalCategory
from models.custom_types import CategoryType
from db.operations.category_operations import CategoryOperations
from db.operations.debit_operation import DebitOperations
>>>>>>> ref/backend
from exceptions import DatabaseOperationException 
from sqlalchemy.orm import selectinload


class TransactionOperations:

    @staticmethod
    def _base_query():
        return select(Transaction).options(
            selectinload(Transaction.groups),
            selectinload(Transaction.user),
            selectinload(Transaction.category),
            selectinload(Transaction.debits).selectinload(Debit.user),
        )

    @staticmethod
    def _to_internal_transaction(transaction: Transaction) -> InternalTransaction:
        group_id: int | None = None
        if getattr(transaction, "groups", None):
            if len(transaction.groups) > 0:
                group_id = transaction.groups[0].id

        if group_id is None:
            raise DatabaseOperationException("Transaction has no group")

        payer = getattr(transaction, "user", None)
        if payer is None:
            raise DatabaseOperationException("Transaction payer not loaded")

        category = getattr(transaction, "category", None)
        if category is None:
            raise DatabaseOperationException("Transaction category not loaded")

        group = transaction.groups[0]
        internal_debits = [DebitOperations._to_internal_debit(d) for d in getattr(transaction, "debits", [])]

        return InternalTransaction(
            id=transaction.id,
            purpose=transaction.purpose,
            amount=transaction.amount,
            date=transaction.date,
            payer=InternalUserRef(
                id=payer.id,
                username=payer.username,
                email=payer.email,
                firstname=payer.first_name,
                lastname=payer.last_name,
            ),
            category=InternalCategory(name=CategoryType(category.name)),
            group=InternalGroupRef(id=group.id, title=group.title),
            debits=internal_debits,
        )
    
    @staticmethod
    def get_all_transactions(db: Session) -> list[InternalTransaction]:
        try:
            transactions = db.execute(TransactionOperations._base_query()).scalars().all()
            return [TransactionOperations._to_internal_transaction(t) for t in transactions]
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    @staticmethod
    def get_transaction_by_id(db: Session, transaction_id: int) -> InternalTransaction | None:
        try:
            result = db.execute(
                TransactionOperations._base_query().where(Transaction.id == transaction_id)
            )
            transaction = result.scalars().one_or_none()
            if transaction is None:
                return None
            return TransactionOperations._to_internal_transaction(transaction)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    @staticmethod
    def create_transaction(db: Session, transaction_data: InternalTransactionCreate) -> InternalTransaction:
        try:
            group = db.execute(
            select(Group).where(Group.id == transaction_data.group.id)).scalar_one_or_none()
            
            if not group:
                raise DatabaseOperationException("Group not found")
            #group_mapping =TransactionOperations.add_transaction_to_group(new_transaction.id, transaction_data.group_id)

            category_id = CategoryOperations.get_category_id_by_name(db, transaction_data.category.name)
            if category_id is None:
                raise DatabaseOperationException(
                    f"Category {transaction_data.category.name.value} not found"
                )

            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
<<<<<<< HEAD
                user_id=transaction_data.user_id,
                category_id=transaction_data.category_id,
                group_id=transaction_data.group_id
=======
                user_id=transaction_data.payer.id,
                category_id=category_id,
>>>>>>> ref/backend
            )

            new_transaction.groups.append(group)

            db.add(new_transaction)
            db.commit()
            db.refresh(new_transaction)

<<<<<<< HEAD
            return new_transaction

=======
            created = db.execute(
                TransactionOperations._base_query().where(Transaction.id == new_transaction.id)
            ).scalars().one_or_none()
            if created is None:
                raise DatabaseOperationException("Failed to reload created transaction")
            return TransactionOperations._to_internal_transaction(created)
>>>>>>> ref/backend
    
        except Exception as e:
            db.rollback()
            raise DatabaseOperationException("Failed to create transaction") from e
        
            
    @staticmethod
    def add_transaction_to_group(db: Session, transaction_id: int,group_id: int) -> bool:
        try:
            transaction = db.execute(
                select(Transaction).where(Transaction.id == transaction_id) #SELECT * FROM transactions WHERE id = :transaction_id

            ).scalar_one_or_none()

            if not transaction:
                return False

            group = db.execute(
                select(Group).where(Group.id == group_id)
            ).scalar_one_or_none()

            if not group:
                return False

            if group not in transaction.groups:
                transaction.groups.append(group)

            db.commit()
            return True

        except Exception as e:
            db.rollback()
            raise DatabaseOperationException(
                "Failed to link transaction to group"
            ) from e

        
    @staticmethod
    def update_transaction(db: Session, transaction_id: int, transaction_data: InternalTransactionUpdate) -> InternalTransaction:
        try:
            transaction = db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()
            if not transaction:
                raise DatabaseOperationException("Transaction not found")

            # nur Felder setzen, die nicht None sind
            if transaction_data.purpose is not None:
                transaction.purpose = transaction_data.purpose
            if transaction_data.amount is not None:
                transaction.amount = transaction_data.amount
            if transaction_data.date is not None:
                transaction.date = transaction_data.date
            if transaction_data.payer is not None:
                transaction.user_id = transaction_data.payer.id
            if transaction_data.category is not None:
                category_id = CategoryOperations.get_category_id_by_name(db, transaction_data.category.name)
                if category_id is None:
                    raise DatabaseOperationException(
                        f"Category {transaction_data.category.name.value} not found"
                    )
                transaction.category_id = category_id
            if transaction_data.group is not None:
                group = db.execute(
                    select(Group).where(Group.id == transaction_data.group.id)
                ).scalar_one_or_none()
                if not group:
                    raise DatabaseOperationException("Group not found")
                if group not in transaction.groups:
                    transaction.groups.append(group)

            db.commit()
            updated = db.execute(
                TransactionOperations._base_query().where(Transaction.id == transaction_id)
            ).scalars().one_or_none()
            if updated is None:
                raise DatabaseOperationException("Failed to reload updated transaction")
            return TransactionOperations._to_internal_transaction(updated)

        except Exception as e:
            db.rollback()
            raise DatabaseOperationException(
                "Failed to update transaction"
            ) from e
   
        
    @staticmethod
    def delete_transaction(db: Session,transaction_id: int) -> bool:
        try:
            transaction = db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()
            if not transaction:
                return False

            db.delete(transaction)
            db.commit()

            return True

        except Exception as e:
            db.rollback()
            raise DatabaseOperationException("Failed to delete transaction") from e

    @staticmethod
    def get_transactions_for_group(db: Session, group_id: int):
        return (
            db.query(Transaction)
            .join(Transaction.groups)
            .filter(Group.id == group_id)
            .options(selectinload(Transaction.debits))
            .all()
        )
