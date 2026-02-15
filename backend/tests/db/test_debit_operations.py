import pytest
from decimal import Decimal
from datetime import time

from app.db.operations.debit_operation import DebitOperations
from app.db.operations.transaction_operations import TransactionOperations
from app.db.operations.group_operations import GroupOperations
from app.db.operations.user_operation import UserOperations

from app.models.user_model import UserCreate
from app.models.group_model import GroupCreate
from app.models.transaction_model import TransactionCreate
from app.models.category_model import CategoryType
from app.exceptions.db_operation_exceptions import EntityNotFound


def make_valid_transaction(user_id: int, group_id: int):
    return TransactionCreate(
        purpose="Move",
        amount=Decimal("30.00"),
        date=int(time()),
        payer_id=user_id,
        group_id=group_id,
        category=CategoryType.Food,
        participants=["u1@test.com"],
    )


def test_get_debit_by_id(db):
    debit_ops = DebitOperations(db)
    assert debit_ops.get_debit_by_id(1) is None


def test_get_debits_for_user(db):
    debit_ops = DebitOperations(db)
    debits = debit_ops.get_debits_for_user(1)
    assert isinstance(debits, list)


def test_get_debits_for_transaction(db):
    debit_ops = DebitOperations(db)
    debits = debit_ops.get_debits_for_transaction(1)
    assert isinstance(debits, list)


def test_delete_debit(db):
    debit_ops = DebitOperations(db)

    #Exception ist korrektes Verhalten
    with pytest.raises(EntityNotFound):
        debit_ops.delete_debit(1)


def test_delete_debits_for_transaction(db):
    debit_ops = DebitOperations(db)
    result = debit_ops.delete_debits_for_transaction(1)
    assert result == 0