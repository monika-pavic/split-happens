from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.transactions import Transaction
from db.schemas.groups import Group
from db.schemas.users import User
from models.transaction_model import TransactionCreate, TransactionUpdate
from db.operations.category_operations import CategoryOperations
from exceptions import DatabaseOperationException 


class TransactionOperations:
    def __init__(self, db: Session):
        self.db = db
        self.categories = CategoryOperations(db)

    def get_all_transactions(self) -> list[Transaction]:
        try:
            transactions = self.db.execute(select(Transaction)).scalars().all()
            return list(transactions)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    def get_transaction_by_id(self, transaction_id: int) -> Transaction | None:
        try:
            result = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            )
            return result.scalars().one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    def create_transaction(self, transaction_data: TransactionCreate) -> Transaction:
        try:
            group = self.db.execute(
                select(Group).where(Group.id == transaction_data.group_id)
            ).scalar_one_or_none()
            
            if not group:
                raise DatabaseOperationException("Group not found")

            payer = self.db.execute(
                select(User).where(User.id == transaction_data.payer_id)
            ).scalar_one_or_none()
            if not payer:
                raise DatabaseOperationException("Payer not found")

            category = self.categories.get_category_by_name(
                transaction_data.category.value
            )
            if not category:
                raise DatabaseOperationException("Category not found")

            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
                user_id=transaction_data.payer_id,
                category_id=category.id,
                group_id=group.id,
            )

            self.db.add(new_transaction)
            self.db.commit()
            self.db.refresh(new_transaction)

            return new_transaction
    
        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to create transaction") from e
        
            
    def add_transaction_to_group(self, transaction_id: int, group_id: int) -> bool:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id) #SELECT * FROM transactions WHERE id = :transaction_id

            ).scalar_one_or_none()

            if not transaction:
                return False

            group = self.db.execute(
                select(Group).where(Group.id == group_id)
            ).scalar_one_or_none()

            if not group:
                return False

            transaction.group_id = group.id

            self.db.commit()
            return True

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException(
                "Failed to link transaction to group"
            ) from e

        
    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> Transaction | None:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()
            if not transaction:
                return None

            # nur Felder setzen, die nicht None sind
            if transaction_data.purpose is not None:
                transaction.purpose = transaction_data.purpose
            if transaction_data.amount is not None:
                transaction.amount = transaction_data.amount  # type: ignore[assignment]
            if transaction_data.date is not None:
                transaction.date = transaction_data.date  # type: ignore[assignment]
            if transaction_data.category is not None:
                category = self.categories.get_category_by_name(
                    transaction_data.category.value
                )
                if not category:
                    raise DatabaseOperationException("Category not found")
                transaction.category_id = category.id

            self.db.commit()
            self.db.refresh(transaction)
            return transaction

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException(
                "Failed to update transaction"
            ) from e
   
        
    def delete_transaction(self, transaction_id: int) -> bool:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()
            if not transaction:
                return False

            self.db.delete(transaction)
            self.db.commit()

            return True

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to delete transaction") from e
