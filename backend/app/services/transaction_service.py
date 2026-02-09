from __future__ import annotations

import logging
from logging import Logger

from sqlalchemy.orm import Session
from decimal import Decimal

from db.operations.debit_operation import DebitOperations
from db.operations.transaction_operations import TransactionOperations
from db.operations.user_operation import UserOperations
from models import TransactionResponse, TransactionCreate, TransactionUpdate
from exceptions import (
    DatabaseOperationException,
    EntityNotFound,
    FailedToGetTransactionsException,
    TransactionNotFoundException,
)
from pydantic import ValidationError as PydanticValidationError
from models import DebitCreate
from services.balance_service import BalanceService
from db.schemas.transactions import Transaction
from services.split_service import build_equal_split_debits
from services.settlement_service import SettlementService


class TransactionService:
    def __init__(
        self,
        db: Session,
        transactions: TransactionOperations | None = None,
        debits: DebitOperations | None = None,
        users: UserOperations | None = None,
        logger: Logger | None = None,
    ):
        self.db = db
        self.logger = logger or logging.getLogger(self.__class__.__name__)
        self.transactions = transactions or TransactionOperations(db, logger=self.logger)
        self.debits = debits or DebitOperations(db, logger=self.logger)
        self.users = users or UserOperations(db, logger=self.logger)

    def get_all_transactions(self) -> list[TransactionResponse]:
        database_transactions = self.transactions.get_all_transactions()
        try:
            transactions: list[TransactionResponse] = [
                TransactionResponse.model_validate(c, from_attributes=True)
                for c in database_transactions
            ]
        except PydanticValidationError as e:
            raise FailedToGetTransactionsException("Failed to convert database categories to pydantic model") from e

        return transactions

    def get_transaction_by_id(self, transaction_id: int) -> TransactionResponse:
        transaction = self.transactions.get_transaction_by_id(transaction_id)
        if not transaction:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found")
        return TransactionResponse.model_validate(transaction, from_attributes=True)
    
    def create_transaction(self, transaction_data: TransactionCreate) -> TransactionResponse:
        try:
            new_transaction = self.transactions.create_transaction(transaction_data)

            if not transaction_data.participants:
                return TransactionResponse.model_validate(
                    new_transaction,
                    from_attributes=True,
                )

            participant_users = []
            for email in transaction_data.participants:
                user = self.users.get_user_by_email(str(email))
                if not user:
                    raise DatabaseOperationException(
                        f"Participant with email {email} not found"
                    )
                participant_users.append(user)

            share = (Decimal(transaction_data.amount) / Decimal(len(participant_users))).quantize(
                Decimal("0.01")
            )

            debit_payloads = [
                DebitCreate(
                    amount=share,
                    transaction_id=new_transaction.id,
                    user_id=u.id,
                )
                for u in participant_users
            ]

            self.debits.create_debits(debit_payloads)

        
            balance_service = BalanceService(self.db)

            group_id = transaction_data.group_id
            payer_id = new_transaction.user_id
            total_amount = Decimal(transaction_data.amount)

            # payer bekommt Geld
            balance_service.add_to_balance(
                group_id=group_id,
                user_id=payer_id,
                amount=total_amount,
            )

            # Teilnehmer schulden Geld
            for debit in debit_payloads:
                balance_service.subtract_from_balance(
                    group_id=group_id,
                    user_id=debit.user_id,
                    amount=debit.amount,
                )

            self.db.commit()

            tx = self.transactions.get_transaction_by_id(new_transaction.id)
            self.logger.info("Transaction created id=%s", new_transaction.id)
            return TransactionResponse.model_validate(tx, from_attributes=True)

        except Exception as e:
            raise DatabaseOperationException("Failed to create transaction") from e

        
    def update_transaction(self, transaction_id: int, transaction_data: TransactionUpdate) -> TransactionResponse:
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

            

    def delete_transaction(self, transaction_id: int) -> None:
        try:
            self.transactions.delete_transaction(transaction_id)
        except EntityNotFound as e:
            raise TransactionNotFoundException(f"Transaction with id {transaction_id} not found") from e
        

    def create_expense_and_calculate_settlement(
        *,
        db,
        payer_id: int,
        participant_ids: list[int],
        total_amount: float,
        purpose: str,
        category_id: int,
        date,
    ):
        # calculate
        debits = build_equal_split_debits(
            total_amount=total_amount,
            participant_ids=participant_ids,
        )

        # save
        transaction = Transaction(
            user_id=payer_id,
            amount=total_amount,
            purpose=purpose,
            category_id=category_id,
            date=date,
            debits=debits,
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        # Settlement important transactions
        transactions = (
            db.query(Transaction)
            .filter(Transaction.id == transaction.id)
            .all()
        )

        # start algorithm
        payments = SettlementService().calculate_settlements(transactions)

        return {
            "transaction": transaction,
            "payments": payments,
        }