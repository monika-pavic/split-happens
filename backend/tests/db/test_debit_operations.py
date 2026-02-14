import pytest
from datetime import date
from decimal import Decimal

from app.db.operations.debit_operation import DebitOperations
from app.db.operations.transaction_operations import TransactionOperations
from app.db.operations.user_operation import UserOperations
from app.db.operations.group_operations import GroupOperations
from app.db.operations.category_operations import CategoryOperations

from app.models.user_model import UserCreate
from app.models.group_model import GroupCreate
from app.models.transaction_model import TransactionCreate
from app.models.debit_model import DebitCreate
from app.models.custom_types.category_type import CategoryType
from app.exceptions import EntityNotFound


# --------------------------------------------------
# Helper setup
# --------------------------------------------------

def setup_transaction(db):
    user_ops = UserOperations(db)
    group_ops = GroupOperations(db)
    tx_ops = TransactionOperations(db)

    user = user_ops.create_new_user(
        UserCreate(
            username="u1",
            email="u1@mail.com",
            password="Password1!",
            firstname="A",
            lastname="B",
        )
    )

    group = group_ops.create_new_group(
        GroupCreate(
            title="G1",
            password="1234",
            group_members=[],
        )
    )

    tx = tx_ops.create_transaction(
        TransactionCreate(
            purpose="Dinner",
            amount=Decimal("100.00"),
            date=date.today(),
            payer_id=user.id,
            group_id=group.id,
            category=CategoryType.Food,
            participants=[],
        )
    )

    return user, tx


# --------------------------------------------------
# CREATE
# --------------------------------------------------

def test_create_debits(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debits = debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("50.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])

    assert len(debits) == 1
    assert debits[0].id is not None
    assert debits[0].amount == Decimal("50.00")


# --------------------------------------------------
# GET
# --------------------------------------------------

def test_get_debit_by_id(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debit = debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("40.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])[0]

    found = debit_ops.get_debit_by_id(debit.id)

    assert found is not None
    assert found.id == debit.id


def test_get_debits_for_user(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("25.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])

    result = debit_ops.get_debits_for_user(user.id)

    assert len(result) == 1


def test_get_debits_for_transaction(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("30.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])

    result = debit_ops.get_debits_for_transaction(tx.id)

    assert len(result) == 1


# --------------------------------------------------
# DELETE
# --------------------------------------------------

def test_delete_debit(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debit = debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("20.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])[0]

    debit_ops.delete_debit(debit.id)

    assert debit_ops.get_debit_by_id(debit.id) is None


def test_delete_debits_for_transaction(db):
    user, tx = setup_transaction(db)
    debit_ops = DebitOperations(db)

    debit_ops.create_debits([
        DebitCreate(
            amount=Decimal("10.00"),
            transaction_id=tx.id,
            user_id=user.id,
        )
    ])

    count = debit_ops.delete_debits_for_transaction(tx.id)

    assert count == 1
    assert debit_ops.get_debits_for_transaction(tx.id) == []
