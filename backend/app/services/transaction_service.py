from __future__ import annotations

import logging
from logging import Logger
from decimal import Decimal

from sqlalchemy.orm import Session
from pydantic import ValidationError as PydanticValidationError

from app.db.schemas.users import User
from app.services.group_service import GroupService
from app.db.operations.debit_operation import DebitOperations
from app.db.operations.transaction_operations import TransactionOperations
from app.db.operations.user_operation import UserOperations
from app.models import TransactionResponse, TransactionCreate, TransactionUpdate, DebitCreate
from app.exceptions import (
    DatabaseOperationException,
    EntityNotFound,
    FailedToGetTransactionsException,
    TransactionNotFoundException,
)
from app.services.balance_service import BalanceService


class TransactionService:
    """
    Transaction CRUD and expense allocation operations layer.
    - Wraps TransactionOperations with balance updates and debit calculations
    - Orchestrates debits, balances, and transaction persistence
    """

    def __init__(
        self,
        db: Session,
        transactions: TransactionOperations | None = None,
        debits: DebitOperations | None = None,
        users: UserOperations | None = None,
        logger: Logger | None = None,
        group_service: GroupService | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.transactions = transactions or TransactionOperations(db, logger=self.logger)
        self.debits = debits or DebitOperations(db, logger=self.logger)
        self.users = users or UserOperations(db, logger=self.logger)
        self.group_service = group_service or GroupService(db, logger=self.logger)

    # ========================================================================
    # GET Operations
    # ========================================================================

    def __assert_user_is_transactios_creator(self, transaction_id: int, user_id: int) -> None:
        transaction = self.transactions.get_transaction_by_id(transaction_id)
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")

        if transaction.payer_id != user_id:
            raise EntityNotFound(f"User {user_id} is not the creator of transaction {transaction_id}")

    def get_all_transactions(self) -> list[TransactionResponse]:
        """Fetch all transactions from database with validation."""
        database_transactions = self.transactions.get_all_transactions()
        try:
            transactions: list[TransactionResponse] = [
                TransactionResponse.model_validate(c, from_attributes=True)
                for c in database_transactions
            ]
        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert database transactions to pydantic model") from e

        return transactions

    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse:
        """Fetch transaction by ID with validation."""
        transaction = self.transactions.get_transaction_by_id(transaction_id)
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")
        return TransactionResponse.model_validate(transaction, from_attributes=True)
    
    def get_transactions_for_group(
        self, group_id: int, caller_id: int
    ) -> list[TransactionResponse]:
        """
        Return all transactions for a group if caller is member.
        """
        # Check membership
        self.group_service.validate_user_is_group_member(group_id, caller_id)

        try:
            txs = self.transactions.get_transactions_for_group(group_id)

            return [
                TransactionResponse.model_validate(tx, from_attributes=True)
                for tx in txs
            ]

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to get group transactions"
            ) from e


    # ========================================================================
    # CREATE Operations
    # ========================================================================

    def create_transaction(self, transaction_data: TransactionCreate, caller_id: int) -> TransactionResponse:
        """
        Create a transaction and split costs equally among participants.
        Calculates debits, updates balances, and persists everything atomically.
        """
        self.group_service.validate_user_is_group_member(transaction_data.group_id, caller_id)
        try:
            # Create transaction in database
            new_transaction = self.transactions.create_transaction(transaction_data)
            print("DEBUG participants:", transaction_data.participants)

            # If no participants, return early
            if not transaction_data.participants:
                return TransactionResponse.model_validate(
                    new_transaction,
                    from_attributes=True,
                )

            # ----------------------------------------------------
            # Build participant list
            # ----------------------------------------------------
            participant_ids = []

            for user_email in transaction_data.participants:
                user: User = self.users.get_user_by_email(user_email)
                if not user:
                    raise DatabaseOperationException(
                        f"Participant with email {user_email} not found"
                    )
                participant_ids.append(user.id)

            # FIX: payer muss immer Teilnehmer sein
            if transaction_data.payer_id not in participant_ids:
                participant_ids.append(transaction_data.payer_id)

            # ----------------------------------------------------
            # Allocate expense
            # ----------------------------------------------------
            from models.transaction_model import Transaction_Calculation

            # Use BalanceService to allocate expense (debits + balance update)
            from app.models.transaction_model import Transaction_Calculation
            
            tx_calc = Transaction_Calculation(
                transaction_id=new_transaction.id,
                amount=Decimal(str(transaction_data.amount)),
                user_id=transaction_data.payer_id,
                transaction_participants=participant_ids,
            )

            balance_service = BalanceService(self.db)
            balance_service.allocate_expense(
                group_id=transaction_data.group_id,
                tx_calculation=tx_calc,
            )

            # Reload transaction with relationships
            tx = self.transactions.get_transaction_by_id(new_transaction.id)
            self.logger.info(f"Transaction created id={new_transaction.id}")
            return TransactionResponse.model_validate(tx, from_attributes=True)

        except EntityNotFound:
            raise
        except PydanticValidationError as e:
            raise FailedToGetTransactionsException(
                "Failed to convert created transaction to response model"
            ) from e
        except Exception as e:
            self.logger.exception("Error creating transaction")
            raise DatabaseOperationException("Failed to create transaction") from e


    # ========================================================================
    # UPDATE Operations
    # ========================================================================

    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate, caller_id: int) -> TransactionResponse:
        self.__assert_user_is_transactios_creator(transaction_id, caller_id)
        try:
            transaction = self.transactions.update_transaction(transaction_id, transaction_data)
        except EntityNotFound as e:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found") from e

        try:
            # Recalculate debits if participants or amount changed
            if transaction_data.participants is not None or transaction_data.amount is not None:
                if transaction_data.participants is not None:
                    participant_users = []
                    for email in transaction_data.participants:
                        user = self.users.get_user_by_email(str(email))

                        if not user:
                            raise DatabaseOperationException(
                                f"Participant with email {email} not found"
                            )
                        participant_users.append(user)
                else:
                    participant_users = transaction.participants

                amount = (
                    transaction_data.amount
                    if transaction_data.amount is not None
                    else Decimal(str(transaction.amount))
                )
                if participant_users:
                    self.debits.delete_debits_for_transaction(transaction.id)
                    share = (Decimal(amount) / Decimal(len(participant_users))).quantize(
                        Decimal("0.01")
                    )
                    debit_payloads = [
                        DebitCreate(
                            amount=share,
                            transaction_id=transaction.id,
                            user_id=u.id,
                        )
                        for u in participant_users
                    ]
                    self.debits.create_debits(debit_payloads)

            tx = self.transactions.get_transaction_by_id(transaction.id)
            return TransactionResponse.model_validate(tx, from_attributes=True)

        except PydanticValidationError as e:
            raise FailedToGetTransactionsException(
                "Failed to convert updated transaction"
            ) from e

        except Exception as e:
            raise DatabaseOperationException(
                "Failed to update transaction"
            ) from e

    # ========================================================================
    # DELETE Operations
    # ========================================================================

    def delete_transaction(self, transaction_id: int, caller_id: int) -> None:
        self.__assert_user_is_transactios_creator(transaction_id, caller_id)
        """Delete transaction by ID with error handling."""
        try:
            self.transactions.delete_transaction(transaction_id)
        except EntityNotFound as e:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found") from e