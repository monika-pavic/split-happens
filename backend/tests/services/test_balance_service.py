import pytest
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.services.balance_service import BalanceService
from app.db.schemas.balance import Balance, Base


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    TestingSessionLocal = sessionmaker(bind=engine)

    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()

def test_to_cents():
    assert BalanceService._to_cents(Decimal("1.00")) == 100
    assert BalanceService._to_cents(Decimal("1.005")) == 101


def test_from_cents():
    assert BalanceService._from_cents(100) == Decimal("1.00")
    assert BalanceService._from_cents(1) == Decimal("0.01")


def test_add_to_balance_creates_and_updates(db_session):
    service = BalanceService(db_session)

    new_amount = service.add_to_balance(1, 10, Decimal("50.00"))

    assert new_amount == Decimal("50.00")

    updated = service.add_to_balance(1, 10, Decimal("25.00"))
    assert updated == Decimal("75.00")


def test_subtract_from_balance(db_session):
    service = BalanceService(db_session)

    service.add_to_balance(1, 10, Decimal("100.00"))
    updated = service.subtract_from_balance(1, 10, Decimal("30.00"))

    assert updated == Decimal("70.00")


def test_get_balance_default_zero(db_session):
    service = BalanceService(db_session)

    balance = service.get_balance(1, 99)

    assert balance == Decimal("0.00")


def test_reset_balance(db_session):
    service = BalanceService(db_session)

    service.add_to_balance(1, 10, Decimal("100.00"))
    service.reset_balance(1, 10)

    assert service.get_balance(1, 10) == Decimal("0.00")


def test_get_group_balances(db_session):
    service = BalanceService(db_session)

    service.add_to_balance(1, 1, Decimal("10.00"))
    service.add_to_balance(1, 2, Decimal("20.00"))

    balances = service.get_group_balances(1)

    assert balances == {
        1: Decimal("10.00"),
        2: Decimal("20.00"),
    }


class DummyTx:
    def __init__(self, transaction_id, user_id, amount, participants):
        self.transaction_id = transaction_id
        self.user_id = user_id
        self.amount = amount
        self.transaction_participants = participants


def test_calculate_debits_equal_split(db_session):
    service = BalanceService(db_session)

    tx = DummyTx(
        transaction_id=1,
        user_id=1,
        amount=Decimal("90.00"),
        participants=[1, 2, 3]
    )

    debits = service.calculate_debits(tx)

    assert len(debits) == 2  # payer excluded

    amounts = sorted([d.amount for d in debits])
    assert amounts == [Decimal("30.00"), Decimal("30.00")]


def test_calculate_debits_with_remainder(db_session):
    service = BalanceService(db_session)

    tx = DummyTx(
        transaction_id=1,
        user_id=1,
        amount=Decimal("100.00"),
        participants=[1, 2, 3]
    )

    debits = service.calculate_debits(tx)

    amounts = sorted([d.amount for d in debits])

    # 100 / 3 = 33.33 + 33.33 + 33.34 (payer excluded)
    assert sum(amounts) == Decimal("66.66")


def test_calculate_debits_no_participants(db_session):
    service = BalanceService(db_session)

    tx = DummyTx(
        transaction_id=1,
        user_id=1,
        amount=Decimal("100.00"),
        participants=[]
    )

    debits = service.calculate_debits(tx)

    assert debits == []

