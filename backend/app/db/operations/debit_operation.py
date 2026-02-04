from sqlalchemy.orm import Session
from sqlalchemy import select

from db.schemas.debits import Debit
from models import DebitCreate
from models.debit_model import DebitResponse
from exceptions import (
    DatabaseOperationException)

class DebitOperations:

    @staticmethod
    def _to_debit_response(debit: Debit) -> DebitResponse:
        return DebitResponse.model_validate(debit)

    @staticmethod
    def get_debit_by_id(db: Session, debit_id: int) -> DebitResponse | None:
        try:
            debit = db.execute(select(Debit).where(Debit.id == debit_id)).scalar_one_or_none()
            if debit is None:
                return None
            return DebitOperations._to_debit_response(debit)
        except Exception as e:
            raise DatabaseOperationException("Failed to get debit by id") from e

    @staticmethod
    def get_debits_for_user(db: Session, user_id: int) -> list[DebitResponse]:
        try:    
            debits = (
                db.execute(select(Debit).where(Debit.user_id == user_id)).scalars().all()
            )
            return [DebitOperations._to_debit_response(d) for d in debits]
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for user") from e
        
    @staticmethod
    def get_debits_for_transaction(db: Session, transaction_id: int) -> list[DebitResponse]:
        try:    
            debits = (
                db.execute(select(Debit).where(Debit.transaction_id == transaction_id)).scalars().all()
            )
            return [DebitOperations._to_debit_response(d) for d in debits]
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for transaction") from e

    @staticmethod
    def get_total_debt_for_user(
        db: Session,
        user_id: int) -> list[DebitResponse]:
        try:
            result = db.execute(
                select(Debit).where(Debit.user_id == user_id)
            )
            debits = result.scalars().all()
            return [DebitOperations._to_debit_response(d) for d in debits]

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to retrieve debits for user"
            ) from e
        
    @staticmethod
    def create_debit(db: Session, debits_data: list[DebitCreate]) -> list[DebitResponse]:
        try:
            debits = [
                Debit(
                    amount= d.amount, 
                    transaction_id = d.transaction_id,
                    user_id = d.user_id
                )
                for d in debits_data
            ]

            db.add_all(debits)
            db.commit()
            
            for d in debits:
                db.refresh(d)

            return [DebitOperations._to_debit_response(d) for d in debits]
        except Exception as e:
            raise DatabaseOperationException("Failed to create debits") from e


    @staticmethod
    def delete_debit(db: Session, debit_id: int) -> bool:
        try:
            debit = db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()

            if not debit:
                return False

            db.delete(debit)
            db.commit()
            return True

        except Exception as e:
            raise DatabaseOperationException("Failed to delete debit") from e