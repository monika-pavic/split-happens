from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import select, delete, func
from decimal import Decimal

from db.schemas.debits import Debit
from models import DebitCreate
from exceptions import (
    DatabaseOperationException,
    EntityNotFound,
)

class DebitOperations:
    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)

    def get_debit_by_id(self, debit_id: int) -> Debit:
        try:
            debit = self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()
            
            if not debit:
                raise EntityNotFound("Debit", {"id": debit_id})
            
            return debit
        except EntityNotFound:
            raise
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

    def get_total_debt_for_user(self, user_id: int) -> Decimal:
        """Berechnet die Gesamtschuld eines Benutzers across all transactions."""
        try:
            result = self.db.execute(
                select(func.sum(Debit.amount)).where(Debit.user_id == user_id)
            ).scalar()
            return result or Decimal("0.00")
        except Exception as e:
            raise DatabaseOperationException(
                "Failed to calculate total debt for user"
            ) from e
        
    def create_debits(self, debits_data: list[DebitCreate]) -> list[Debit]:
        try:
            debits = [
                Debit(
                    amount=d.amount, 
                    transaction_id=d.transaction_id,
                    user_id=d.user_id,
                    group_id=d.group_id  # Hinzugefügt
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
            self.logger.error(f"Failed to create debits: {e}")
            raise DatabaseOperationException("Failed to create debits") from e


    def delete_debit(self, debit_id: int) -> None:
        try:
            debit = self.db.execute(
                select(Debit).where(Debit.id == debit_id)
            ).scalar_one_or_none()

            if not debit:
                raise EntityNotFound("Debit", {"id": debit_id})

            self.db.delete(debit)
            self.db.commit()
            self.logger.info(f"Debit {debit_id} deleted successfully")

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.error(f"Failed to delete debit {debit_id}: {e}")
            raise DatabaseOperationException("Failed to delete debit") from e

    def delete_debits_for_transaction(self, transaction_id: int) -> int:
        try:
            result = self.db.execute(
                delete(Debit).where(Debit.transaction_id == transaction_id)
            )
            self.db.commit()
            rowcount = getattr(result, "rowcount", 0)
            deleted = int(rowcount or 0)
            self.logger.info(f"Deleted {deleted} debits for transaction {transaction_id}")
            return deleted
        except Exception as e:
            self.db.rollback()
            self.logger.error(f"Failed to delete debits for transaction {transaction_id}: {e}")
            raise DatabaseOperationException(
                "Failed to delete debits for transaction"
            ) from e