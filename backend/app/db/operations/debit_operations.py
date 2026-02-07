from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from db.schemas.debits import Debit
from models import InternalDebit, InternalDebitCreate
from models.debit_model import InternalTransactionRef
from models.user_model import InternalUserRef
from exceptions import (
    DatabaseOperationException)

class DebitOperations:

    @staticmethod
    def _base_query():
        return select(Debit).options(selectinload(Debit.user))

    @staticmethod
    def _to_internal_debit(debit: Debit) -> InternalDebit:
        user = getattr(debit, "user", None)
        return InternalDebit(
            id=debit.id,
            amount=debit.amount,
            transaction=InternalTransactionRef(id=debit.transaction_id),
            user=(
                InternalUserRef.model_validate(user)
                if user is not None
                else InternalUserRef(id=debit.user_id)
            ),
        )

    @staticmethod
    def get_debit_by_id(db: Session, debit_id: int) -> InternalDebit | None:
        try:
            debit = db.execute(
                DebitOperations._base_query().where(Debit.id == debit_id)
            ).scalar_one_or_none()
            if debit is None:
                return None
            return DebitOperations._to_internal_debit(debit)
        except Exception as e:
            raise DatabaseOperationException("Failed to get debit by id") from e

    @staticmethod
    def get_debits_for_user(db: Session, user_id: int) -> list[InternalDebit]:
        try:    
            debits = (
                db.execute(DebitOperations._base_query().where(Debit.user_id == user_id))
                .scalars()
                .all()
            )
            return [DebitOperations._to_internal_debit(d) for d in debits]
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for user") from e
        
    @staticmethod
    def get_debits_for_transaction(db: Session, transaction_id: int) -> list[InternalDebit]:
        try:    
            debits = (
                db.execute(
                    DebitOperations._base_query().where(Debit.transaction_id == transaction_id)
                )
                .scalars()
                .all()
            )
            return [DebitOperations._to_internal_debit(d) for d in debits]
        except Exception as e:
            raise DatabaseOperationException("Failed to get debits for transaction") from e

    @staticmethod
    def get_total_debt_for_user(
        db: Session,
        user_id: int) -> list[InternalDebit]:
        try:
            result = db.execute(
                DebitOperations._base_query().where(Debit.user_id == user_id)
            )
            debits = result.scalars().all()
            return [DebitOperations._to_internal_debit(d) for d in debits]

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to retrieve debits for user"
            ) from e
        
    @staticmethod
    def create_debit(db: Session, debits_data: list[InternalDebitCreate]) -> list[InternalDebit]:
        try:
            debits = [
                Debit(
                    amount= d.amount, 
                    transaction_id=d.transaction.id,
                    user_id=d.user.id,
                )
                for d in debits_data
            ]

            db.add_all(debits)
            db.commit()

            created_ids = [d.id for d in debits if d.id is not None]
            if not created_ids:
                return []

            created = (
                db.execute(DebitOperations._base_query().where(Debit.id.in_(created_ids)))
                .scalars()
                .all()
            )
            return [DebitOperations._to_internal_debit(d) for d in created]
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