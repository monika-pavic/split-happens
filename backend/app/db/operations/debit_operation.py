from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy import delete

from db.schemas.debits import Debit
from models import DebitCreate
from exceptions import (
    DatabaseOperationException)

class DebitOperations:
    def __init__(self, db: Session):
        self.db = db

    def get_debit_by_id(self, debit_id: int) -> Debit | None:
        try:
            return self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to get debit by id") from e

    def get_debits_for_user(self, user_id: int) -> list[Debit]:
        try:    
            debits = (
                 self.db.execute(
                    select(Debit).where(Debit.user_id == user_id)
                ).scalars()
                .all()
            )
            return list(debits)
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for user") from e
        
    def get_debits_for_transaction(self, transaction_id: int) -> list[Debit]:
        try:    
            debits = (
                 self.db.execute(
                    select(Debit).where(Debit.transaction_id == transaction_id)
                ).scalars()
                .all()
            )
            return list(debits)
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for transaction") from e

    def get_total_debt_for_user(self, user_id: int) -> list[Debit]:
        try:
            result = self.db.execute(
                select(Debit).where(Debit.user_id == user_id)
            )
            return list(result.scalars().all())

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to retrieve debits for user"
            ) from e
        
    def create_debits(self, debits_data: list[DebitCreate]) -> list[Debit]:
        try:
            debits = [
                Debit(
                    amount= d.amount, 
                    transaction_id = d.transaction_id,
                    user_id = d.user_id
                )
                for d in debits_data
            ]

            self.db.add_all(debits)
            self.db.commit()
            
            for d in debits:
                self.db.refresh(d)

            return debits
        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to create debits") from e


    def delete_debit(self, debit_id: int) -> bool:
        try:
            debit = self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()

            if not debit:
                return False

            self.db.delete(debit)
            self.db.commit()
            return True

        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException("Failed to delete debit") from e

    def delete_debits_for_transaction(self, transaction_id: int) -> int:
        try:
            result = self.db.execute(
                delete(Debit).where(Debit.transaction_id == transaction_id)
            )
            self.db.commit()
            rowcount = getattr(result, "rowcount", 0)
            return int(rowcount or 0)
        except Exception as e:
            self.db.rollback()
            raise DatabaseOperationException(
                "Failed to delete debits for transaction"
            ) from e