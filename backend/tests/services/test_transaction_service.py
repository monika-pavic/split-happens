import pytest


from unittest.mock import MagicMock
from decimal import Decimal
from datetime import date

from app.services.transaction_service import TransactionService
from app.exceptions import (
    TransactionNotFoundException,
    DatabaseOperationException,
    EntityNotFound,
)
from app.models.transaction_model import (
    TransactionCreate,
    TransactionUpdate,
)


# ==========================================================
# GET ALL
# ==========================================================

def test_get_all_transactions_success(mocker):
    db = MagicMock()
    mock_ops = MagicMock()

    fake_tx = MagicMock()
    mock_ops.get_all_transactions.return_value = [fake_tx]

    service = TransactionService(db, transactions=mock_ops)

    mocker.patch(
        "app.services.transaction_service.TransactionResponse.model_validate",
        return_value=MagicMock()
    )

    result = service.get_all_transactions()

    assert len(result) == 1
    mock_ops.get_all_transactions.assert_called_once()


# ==========================================================
# GET BY ID
# ==========================================================

def test_get_transaction_by_id_success(mocker):
    db = MagicMock()
    mock_ops = MagicMock()

    fake_tx = MagicMock()
    mock_ops.get_transaction_by_id.return_value = fake_tx

    service = TransactionService(db, transactions=mock_ops)

    mocker.patch(
        "app.services.transaction_service.TransactionResponse.model_validate",
        return_value=MagicMock()
    )

    result = service.get_transaction_by_id(1)

    assert result is not None

pytest.skip(allow_module_level=True)
def test_get_transaction_by_id_not_found():
    db = MagicMock()
    mock_ops = MagicMock()
    mock_ops.get_transaction_by_id.return_value = None

    service = TransactionService(db, transactions=mock_ops)

    with pytest.raises(TransactionNotFoundException):
        service.get_transaction_by_id(1)


# ==========================================================
# CREATE
# ==========================================================

def test_create_transaction_without_participants(mocker):
    db = MagicMock()
    mock_tx_ops = MagicMock()

    fake_tx = MagicMock(id=1)
    mock_tx_ops.create_transaction.return_value = fake_tx

    service = TransactionService(db, transactions=mock_tx_ops)

    mocker.patch(
        "app.services.transaction_service.TransactionResponse.model_validate",
        return_value=MagicMock()
    )

    tx_data = TransactionCreate(
    date=1700000000,
    purpose="Food",
    amount=Decimal("100"),
    category="food",
    payer_id=1,
    group_id=1,
    participants=[]
)


    result = service.create_transaction(tx_data, caller_id=1)

    assert result is not None


def test_create_transaction_with_participants(mocker):
    db = MagicMock()
    mock_tx_ops = MagicMock()
    mock_user_ops = MagicMock()

    fake_tx = MagicMock(id=1)
    mock_tx_ops.create_transaction.return_value = fake_tx
    mock_tx_ops.get_transaction_by_id.return_value = fake_tx

    mock_user_ops.get_user_by_id.return_value = MagicMock()

    service = TransactionService(
        db,
        transactions=mock_tx_ops,
        users=mock_user_ops
    )

    mocker.patch(
        "app.services.transaction_service.BalanceService.allocate_expense"
    )

    mocker.patch(
        "app.services.transaction_service.TransactionResponse.model_validate",
        return_value=MagicMock()
    )

    tx_data = TransactionCreate(
    date=1700000000,
    purpose="Food",
    amount=Decimal("90"),
    category="food",
    payer_id=1,
    group_id=1,
    participants=["a@mail.com", "b@mail.com"]
)


    result = service.create_transaction(tx_data, caller_id=1)

    assert result is not None


# ==========================================================
# UPDATE
# ==========================================================

def test_update_transaction_success(mocker):
    db = MagicMock()
    mock_tx_ops = MagicMock()
    mock_debit_ops = MagicMock()

    fake_tx = MagicMock(id=1, payer_id = 1, amount=Decimal("100"), participants=[])
    mock_tx_ops.update_transaction.return_value = fake_tx
    mock_tx_ops.get_transaction_by_id.return_value = fake_tx

    service = TransactionService(
        db,
        transactions=mock_tx_ops,
        debits=mock_debit_ops
    )

    mocker.patch(
        "app.services.transaction_service.TransactionResponse.model_validate",
        return_value=MagicMock()
    )

    update_data = TransactionUpdate(amount=Decimal("50"))

    result = service.update_transaction(1, update_data, caller_id=1)

    assert result is not None


def test_update_transaction_not_found():
    db = MagicMock()
    mock_tx_ops = MagicMock()
    mock_tx_ops.update_transaction.side_effect = EntityNotFound("Transaction")

    service = TransactionService(db, transactions=mock_tx_ops)

    mock_tx_ops.get_transaction_by_id.return_value = None

    with pytest.raises(TransactionNotFoundException):
        service.update_transaction(1, TransactionUpdate(), caller_id=1)


# ==========================================================
# DELETE
# ==========================================================

def test_delete_transaction_success():
    db = MagicMock()
    mock_tx_ops = MagicMock()

    fake_tx = MagicMock(
        id=1,
        payer_id=1 
    )

    mock_tx_ops.get_transaction_by_id.return_value = fake_tx

    service = TransactionService(db, transactions=mock_tx_ops)
    service.delete_transaction(1, caller_id=1)

    mock_tx_ops.delete_transaction.assert_called_once()


def test_delete_transaction_not_found():
    db = MagicMock()
    mock_tx_ops = MagicMock()
    mock_tx_ops.delete_transaction.side_effect = EntityNotFound("Transaction")

    service = TransactionService(db, transactions=mock_tx_ops)

    mock_tx_ops.get_transaction_by_id.return_value = None

    with pytest.raises(TransactionNotFoundException):
        service.delete_transaction(1, caller_id=1)
