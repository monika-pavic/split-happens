from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.transactions import Transaction
from db.schemas.groups import Group
from models.transaction_model import TransactionCreate, TransactionUpdate, TransactionResponse
from exceptions import DatabaseOperationException 
from sqlalchemy.orm import selectinload


class TransactionOperations:
    @staticmethod
    def get_all_transactions(db: Session) -> list[Transaction]:
        try:
            return db.execute(select(Transaction)).scalars().all()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e
        
    @staticmethod
    def get_transaction_by_id(db: Session, transaction_id: int) -> Transaction | None:
        try:
            result = db.execute(select(Transaction).where(Transaction.id == transaction_id))
            return result.scalars().one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    @staticmethod
    def create_transaction(db: Session,transaction_data: TransactionCreate) -> Transaction:
        try:
            group = db.execute(
            select(Group).where(Group.id == transaction_data.group_id)).scalar_one_or_none()
            
            if not group:
                raise DatabaseOperationException("Group not found")
            #group_mapping =TransactionOperations.add_transaction_to_group(new_transaction.id, transaction_data.group_id)

            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
                user_id=transaction_data.user_id,
                category_id=transaction_data.category_id,
                group_id=transaction_data.group_id
            )

            new_transaction.groups.append(group)

            db.add(new_transaction)
            db.commit()
            db.refresh(new_transaction)

            return new_transaction

    
        except Exception as e:
            print("DB ERROR get_all_transactions:", repr(e))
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
    def update_transaction(db: Session, transaction_id: int, transaction_data: TransactionUpdate) -> Transaction:
        try:
            transaction = db.execute(select(Transaction).where(Transaction.id == transaction_id)).scalar_one_or_none()
            if not transaction:
                return None

            # nur Felder setzen, die nicht None sind
            if transaction_data.purpose is not None:
                transaction.purpose = transaction_data.purpose
            if transaction_data.amount is not None:
                transaction.amount = transaction_data.amount
            if transaction_data.date is not None:
                transaction.date = transaction_data.date
            if transaction_data.user_id is not None:
                transaction.user_id = transaction_data.user_id
            if transaction_data.category_id is not None:
                transaction.category_id = transaction_data.category_id   

            db.commit()
            db.refresh(transaction)
            return transaction

        except Exception as e:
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
