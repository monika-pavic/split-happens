import pytest
from decimal import Decimal
from unittest.mock import MagicMock

from app.services.settlement_service import SettlementService
from app.exceptions import DatabaseOperationException, EntityNotFound

from decimal import Decimal

from decimal import Decimal
from datetime import datetime

class FakeUser:
    def __init__(self):
        self.id = 1
        self.email = "test@test.com"
        self.username = "user"

class FakeGroup:
    def __init__(self):
        self.id = 1
        self.title = "Test Group"

class FakeSettlement:
    def __init__(self):
        self.id = 1
        self.group_id = 1
        self.payer_id = 2
        self.receiver_id = 1
        self.amount = Decimal("50.00")

        self.date_created = datetime.utcnow()
        self.date_paid = None
        self.is_paid = False

        self.group = FakeGroup()
        self.payer = FakeUser()
        self.receiver = FakeUser()


def test_calculate_and_persist_no_payments(mocker):
    db = MagicMock()
    service = SettlementService(db)

    mocker.patch(
        "app.services.settlement_service.CalculationService.calculate_min_cash_flow_for_group",
        return_value=[]
    )

    result = service.calculate_and_persist_settlements(
        group_id=1,
        user_balances={1: Decimal("0.00")}
    )

    assert result == []


def test_calculate_and_persist_success(mocker):
    db = MagicMock()
    service = SettlementService(db)

    payments = [
        {
            "group_id": 1,
            "payer_id": 2,
            "receiver_id": 1,
            "amount": Decimal("50.00")
        }
    ]

    mocker.patch(
        "app.services.settlement_service.CalculationService.calculate_min_cash_flow_for_group",
        return_value=payments
    )

    fake_created = [FakeSettlement()]

    service.settlement_ops.create_settlements = MagicMock(return_value=fake_created)

    result = service.calculate_and_persist_settlements(
        group_id=1,
        user_balances={1: Decimal("50.00"), 2: Decimal("-50.00")}
    )

    assert len(result) == 1
    assert result[0].amount == Decimal("50.00")


def test_calculate_and_persist_raises_database_exception(mocker):
    db = MagicMock()
    service = SettlementService(db)

    mocker.patch(
        "app.services.settlement_service.CalculationService.calculate_min_cash_flow_for_group",
        side_effect=Exception("Boom")
    )

    with pytest.raises(DatabaseOperationException):
        service.calculate_and_persist_settlements(
            group_id=1,
            user_balances={}
        )


def test_mark_settlement_paid_success():
    db = MagicMock()
    service = SettlementService(db)

    fake_settlement = FakeSettlement()
    service.settlement_ops.mark_settlement_paid = MagicMock(return_value=fake_settlement)

    result = service.mark_settlement_paid(1)

    assert result is not None


def test_mark_settlement_paid_entity_not_found():
    db = MagicMock()
    service = SettlementService(db)

    service.settlement_ops.mark_settlement_paid = MagicMock(
        side_effect=EntityNotFound("Not found")
    )

    with pytest.raises(EntityNotFound):
        service.mark_settlement_paid(99)
