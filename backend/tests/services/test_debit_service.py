import pytest
from unittest.mock import MagicMock
from decimal import Decimal

from app.services.debit_service import DebitService
from app.models.transaction_model import Transaction_Calculation
from app.models.debit_model import DebitCreate


# ============================================================
# Utility Method Tests
# ============================================================

def test_to_cents_rounding():
    assert DebitService._to_cents(Decimal("10.00")) == 1000
    assert DebitService._to_cents(Decimal("10.005")) == 1001
    assert DebitService._to_cents(Decimal("0.01")) == 1


def test_from_cents_conversion():
    assert DebitService._from_cents(1000) == Decimal("10.00")
    assert DebitService._from_cents(1) == Decimal("0.01")


# ============================================================
# Calculation Tests
# ============================================================

def test_calculate_debits_no_participants():
    db = MagicMock()
    service = DebitService(db)

    tx = Transaction_Calculation(
        transaction_id=1,
        amount=Decimal("100.00"),
        user_id=1,
        transaction_participants=[]
    )

    result = service.calculate_debits(tx)

    assert result == []


def test_calculate_debits_equal_split():
    db = MagicMock()
    service = DebitService(db)

    tx = Transaction_Calculation(
        transaction_id=1,
        amount=Decimal("90.00"),
        user_id=1,
        transaction_participants=[2, 3, 4]
    )

    debits = service.calculate_debits(tx)

    # payer (1) excluded → 3 participants total → 2 debits
    assert len(debits) == 3

    for d in debits:
        assert isinstance(d, DebitCreate)
        assert d.amount == Decimal("30.00")


def test_calculate_debits_with_remainder_distribution():
    db = MagicMock()
    service = DebitService(db)

    tx = Transaction_Calculation(
        transaction_id=1,
        amount=Decimal("100.00"),
        user_id=1,
        transaction_participants=[1, 2, 3]
    )

    debits = service.calculate_debits(tx)

    # payer excluded → users 2 & 3
    assert len(debits) == 2

    amounts = sorted([d.amount for d in debits])

    # 100 / 3 = 33.33 + remainder → first gets 33.34
    assert amounts == [Decimal("33.33"), Decimal("33.33")]


# ============================================================
# Persistence Tests
# ============================================================

def test_persist_debits_success():
    db = MagicMock()
    mock_ops = MagicMock()

    service = DebitService(db, debit_ops=mock_ops)

    payloads = [
        DebitCreate(transaction_id=1, user_id=2, amount=Decimal("10.00")),
        DebitCreate(transaction_id=1, user_id=3, amount=Decimal("10.00")),
    ]

    service.persist_debits(payloads)

    mock_ops.create_debits.assert_called_once_with(payloads)


def test_persist_debits_empty_list():
    db = MagicMock()
    mock_ops = MagicMock()

    service = DebitService(db, debit_ops=mock_ops)

    service.persist_debits([])

    mock_ops.create_debits.assert_not_called()


def test_persist_debits_raises_exception():
    db = MagicMock()
    mock_ops = MagicMock()
    mock_ops.create_debits.side_effect = Exception("DB error")

    service = DebitService(db, debit_ops=mock_ops)

    payloads = [
        DebitCreate(transaction_id=1, user_id=2, amount=Decimal("10.00"))
    ]

    with pytest.raises(Exception):
        service.persist_debits(payloads)
