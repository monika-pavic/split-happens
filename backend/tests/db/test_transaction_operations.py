import pytest
from datetime import date
from decimal import Decimal

from app.db.operations.transaction_operations import TransactionOperations
from app.db.operations.user_operation import UserOperations
from app.db.operations.group_operations import GroupOperations

from app.models.transaction_model import TransactionCreate, TransactionUpdate
from app.models.user_model import UserCreate
from app.models.group_model import GroupCreate
from app.models.custom_types.category_type import CategoryType

from app.exceptions import EntityNotFound


# ============================================================
# CREATE
# ============================================================

def test_create_transaction_success(db):
    user_ops = UserOperations(db)
    group_ops = GroupOperations(db)
    tx_ops = TransactionOperations(db)

    # create user
    user = user_ops.create_new_user(
        UserCreate(
            username="payer",
            email="payer@mail.com",
            password="Password1!",
            firstname="Pay",
            lastname="Er",
        )
    )

    # create group
    group = group_ops.create_new_group(
        GroupCreate(
            title="TestGroup",
            password="1234",
            group_members=[],
        )
    )

    tx_data = TransactionCreate(
        purpose="Dinner",
        amount=Decimal("100.00"),
        date=date.today(),
        payer_id=user.id,
        group_id=group.id,
        category=CategoryType.Food,
        participants=[],
    )

    tx = tx_ops.create_transaction(tx_data)

    assert tx.id is not None
    assert tx.amount == Decimal("100.00")
    assert tx.purpose == "Dinner"


def test_create_transaction_invalid_group(db):
    tx_ops = TransactionOperations(db)

    tx_data = TransactionCreate(
        purpose="Test",
        amount=Decimal("10.00"),
        date=date.today(),
        payer_id=999,
        group_id=999,
        category=CategoryType.Food,
        participants=[],
    )

    with pytest.raises(EntityNotFound):
        tx_ops.create_transaction(tx_data)


# ============================================================
# READ
# ============================================================

def test_get_all_transactions(db):
    tx_ops = TransactionOperations(db)
    result = tx_ops.get_all_transactions()
    assert isinstance(result, list)


# ============================================================
# UPDATE
# ============================================================

def test_update_transaction_success(db):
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
            purpose="Old",
            amount=Decimal("50.00"),
            date=date.today(),
            payer_id=user.id,
            group_id=group.id,
            category=CategoryType.Food,
            participants=[],
        )
    )

    updated = tx_ops.update_transaction(
        tx.id,
        TransactionUpdate(purpose="New")
    )

    assert updated.purpose == "New"


# ============================================================
# DELETE
# ============================================================

def test_delete_transaction_success(db):
    user_ops = UserOperations(db)
    group_ops = GroupOperations(db)
    tx_ops = TransactionOperations(db)

    user = user_ops.create_new_user(
        UserCreate(
            username="u2",
            email="u2@mail.com",
            password="Password1!",
            firstname="A",
            lastname="B",
        )
    )

    group = group_ops.create_new_group(
        GroupCreate(
            title="G2",
            password="1234",
            group_members=[],
        )
    )

    tx = tx_ops.create_transaction(
        TransactionCreate(
            purpose="DeleteMe",
            amount=Decimal("20.00"),
            date=date.today(),
            payer_id=user.id,
            group_id=group.id,
            category=CategoryType.Food,
            participants=[],
        )
    )

    tx_ops.delete_transaction(tx.id)

    assert tx_ops.get_transaction_by_id(tx.id) is None


# ============================================================
# SPECIAL: MOVE TRANSACTION
# ============================================================

def test_add_transaction_to_group_success(db):
    user_ops = UserOperations(db)
    group_ops = GroupOperations(db)
    tx_ops = TransactionOperations(db)

    user = user_ops.create_new_user(
        UserCreate(
            username="u3",
            email="u3@mail.com",
            password="Password1!",
            firstname="A",
            lastname="B",
        )
    )

    group1 = group_ops.create_new_group(
        GroupCreate(
            title="G1",
            password="1234",
            group_members=[],
        )
    )

    group2 = group_ops.create_new_group(
        GroupCreate(
            title="G2",
            password="1234",
            group_members=[],
        )
    )

    tx = tx_ops.create_transaction(
        TransactionCreate(
            purpose="Move",
            amount=Decimal("30.00"),
            date=date.today(),
            payer_id=user.id,
            group_id=group1.id,
            category=CategoryType.Food,
            participants=[],
        )
    )

    result = tx_ops.add_transaction_to_group(tx.id, group2.id)

    assert result is True
