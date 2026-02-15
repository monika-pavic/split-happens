from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import select


from app.db.schemas.transactions import Transaction
from app.db.schemas.groups import Group
from app.db.schemas.users import User
from app.models.transaction_model import TransactionCreate, TransactionUpdate
from app.db.operations.category_operations import CategoryOperations
from app.exceptions import DatabaseOperationException, EntityNotFound


class TransactionOperations:
    """Database operations for transactions (CRUD)."""

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.categories = CategoryOperations(db, logger=self.logger)

    # ========================================================================
    # GET Operations
    # ========================================================================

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

    # ========================================================================
    # CREATE Operations
    # ========================================================================
    def create_transaction(self, transaction_data: TransactionCreate) -> Transaction:
        """
        Create transaction with validation of all foreign keys (group, user, category).
        Fails early if any referenced entity doesn't exist to maintain referential integrity.
        """
        try:
            # Validate group exists before creating transaction
            group = self.db.execute(
                select(Group).where(Group.id == transaction_data.group_id)
            ).scalar_one_or_none()

            if not group:
                raise EntityNotFound("Group", {"id": transaction_data.group_id})

            # Validate payer (user) exists
            payer = self.db.execute(
                select(User).where(User.id == transaction_data.payer_id)
            ).scalar_one_or_none()
            if not payer:
                raise EntityNotFound("User", {"id": transaction_data.payer_id})

            # Validate category exists (by name, then lookup ID)
            category = self.categories.get_category_by_name(
                transaction_data.category.value
            )
            if not category:
                raise EntityNotFound(
                    "Category", {"name": transaction_data.category.value}
                )

            # All validations passed; create transaction with resolved IDs
            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
                user_id=transaction_data.payer_id,  # payer_id is stored as user_id
                category_id=category.id,
                group_id=group.id,
            )

            self.db.add(new_transaction)
            self.db.commit()
            self.db.refresh(new_transaction)

            return new_transaction

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback creating transaction")
            raise DatabaseOperationException("Failed to create transaction") from e

    # ========================================================================
    # UPDATE Operations
    # ========================================================================

    def update_transaction(
        self, transaction_id: int, transaction_data: TransactionUpdate
    ) -> Transaction:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()
            if not transaction:
                raise EntityNotFound("Transaction", {"id": transaction_id})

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
                    raise EntityNotFound(
                        "Category", {"name": transaction_data.category.value}
                    )
                transaction.category_id = category.id

            self.db.commit()
            self.db.refresh(transaction)
            return transaction

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback updating transaction")
            raise DatabaseOperationException("Failed to update transaction") from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_transaction(self, transaction_id: int) -> None:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()
            if not transaction:
                raise EntityNotFound("Transaction", {"id": transaction_id})

            self.db.delete(transaction)
            self.db.commit()
            return None

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting transaction")
            raise DatabaseOperationException("Failed to delete transaction") from e

    # ========================================================================
    # Special Operations
    # ========================================================================

    def add_transaction_to_group(
        self, transaction_id: int, group_id: int
    ) -> bool:
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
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


    def get_transactions_for_group(self, group_id: int) -> list[Transaction]:
        try:
            transactions = self.db.execute(
                select(Transaction).where(Transaction.group_id == group_id)
            ).scalars().all()

            return list(transactions)

        except Exception as e:
            self.logger.exception("Failed to get transactions for group")
            raise DatabaseOperationException(
                "Failed to get transactions for group"
            ) from e