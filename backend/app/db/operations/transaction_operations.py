from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from sqlalchemy import select
from db.schemas.transactions import Transaction
from db.schemas.groups import Group
from db.schemas.users import User
from models.transaction_model import TransactionCreate, TransactionUpdate
from db.operations.category_operations import CategoryOperations
from exceptions import DatabaseOperationException, EntityNotFound


class TransactionOperations:
    """
    DB-Operationen für Transactions.

    Diese Klasse kümmert sich ausschließlich um:
    - Datenbankzugriffe
    - Speichern, Laden, Aktualisieren und Löschen von Transactions

    WICHTIG:
    Geschäftslogik wie:
    - Split-Berechnung
    - Balance-Updates
    passiert im TransactionService, nicht hier.
    """

    def __init__(self, db: Session, logger: Logger | None = None):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.categories = CategoryOperations(db, logger=self.logger)

    def get_all_transactions(self) -> list[Transaction]:
        """
        Liefert alle Transactions aus der Datenbank.
        """
        try:
            transactions = self.db.execute(select(Transaction)).scalars().all()
            return list(transactions)
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    def get_transaction_by_id(self, transaction_id: int) -> Transaction | None:
        """
        Holt eine einzelne Transaction anhand ihrer ID.
        """
        try:
            result = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            )
            return result.scalars().one_or_none()
        except Exception as e:
            raise DatabaseOperationException("Failed to execute query") from e

    def create_transaction(self, transaction_data: TransactionCreate) -> Transaction:
        """
        Erstellt eine neue Transaction in der Datenbank.

        Ablauf:
        1. Gruppe prüfen
        2. Zahler prüfen
        3. Kategorie prüfen
        4. Transaction speichern

        Hinweis:
        Die Balance-Updates erfolgen später im TransactionService.
        """
        try:
            # =============================
            # 1. Gruppe validieren
            # =============================
            group = self.db.execute(
                select(Group).where(Group.id == transaction_data.group_id)
            ).scalar_one_or_none()

            if not group:
                raise EntityNotFound("Group", {"id": transaction_data.group_id})

            # =============================
            # 2. Zahler validieren
            # =============================
            payer = self.db.execute(
                select(User).where(User.id == transaction_data.payer_id)
            ).scalar_one_or_none()

            if not payer:
                raise EntityNotFound("User", {"id": transaction_data.payer_id})

            # =============================
            # 3. Kategorie validieren
            # =============================
            category = self.categories.get_category_by_name(
                transaction_data.category.value
            )

            if not category:
                raise EntityNotFound(
                    "Category", {"name": transaction_data.category.value}
                )

            # =============================
            # 4. Transaction erstellen
            # =============================
            new_transaction = Transaction(
                purpose=transaction_data.purpose,
                amount=transaction_data.amount,
                date=transaction_data.date,
                user_id=transaction_data.payer_id,
                category_id=category.id,
                group_id=group.id,
            )

            self.db.add(new_transaction)

            # Commit hier, damit:
            # - ID generiert wird
            # - TransactionService danach Debits und Balances erzeugen kann
            self.db.commit()
            self.db.refresh(new_transaction)

            return new_transaction

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback creating transaction")
            raise DatabaseOperationException(
                "Failed to create transaction"
            ) from e

    def update_transaction(
        self,
        transaction_id: int,
        transaction_data: TransactionUpdate,
    ) -> Transaction:
        """
        Aktualisiert eine bestehende Transaction.

        Nur Felder, die nicht None sind, werden geändert.
        """
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()

            if not transaction:
                raise EntityNotFound("Transaction", {"id": transaction_id})

            # =============================
            # Felder aktualisieren
            # =============================
            if transaction_data.purpose is not None:
                transaction.purpose = transaction_data.purpose

            if transaction_data.amount is not None:
                transaction.amount = transaction_data.amount

            if transaction_data.date is not None:
                transaction.date = transaction_data.date

            if transaction_data.category is not None:
                category = self.categories.get_category_by_name(
                    transaction_data.category.value
                )
                if not category:
                    raise EntityNotFound(
                        "Category",
                        {"name": transaction_data.category.value},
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
            raise DatabaseOperationException(
                "Failed to update transaction"
            ) from e

    def delete_transaction(self, transaction_id: int) -> None:
        """
        Löscht eine Transaction aus der Datenbank.
        """
        try:
            transaction = self.db.execute(
                select(Transaction).where(Transaction.id == transaction_id)
            ).scalar_one_or_none()

            if not transaction:
                raise EntityNotFound("Transaction", {"id": transaction_id})

            self.db.delete(transaction)
            self.db.commit()

        except EntityNotFound:
            raise

        except Exception as e:
            self.db.rollback()
            self.logger.warning("Rollback deleting transaction")
            raise DatabaseOperationException(
                "Failed to delete transaction"
            ) from e
