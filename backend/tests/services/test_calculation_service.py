from decimal import Decimal
from app.services.calculation_service import CalculationService


def test_to_cents_basic():
    assert CalculationService._to_cents(Decimal("1.00")) == 100
    assert CalculationService._to_cents(Decimal("0.01")) == 1


def test_to_cents_rounding():
    assert CalculationService._to_cents(Decimal("1.005")) == 101
    assert CalculationService._to_cents(Decimal("1.004")) == 100


def test_from_cents():
    assert CalculationService._from_cents(100) == Decimal("1.00")
    assert CalculationService._from_cents(1) == Decimal("0.01")


def test_calculate_min_cash_flow_simple():
    balances = {
        1: Decimal("100.00"),
        2: Decimal("-100.00"),
    }

    payments = CalculationService.calculate_min_cash_flow(balances)

    assert payments == [
        {
            "payer_id": 2,
            "receiver_id": 1,
            "amount": Decimal("100.00"),
        }
    ]


def test_calculate_min_cash_flow_multiple_debtors():
    balances = {
        1: Decimal("100.00"),
        2: Decimal("-50.00"),
        3: Decimal("-50.00"),
    }

    payments = CalculationService.calculate_min_cash_flow(balances)

    assert len(payments) == 2
    assert {"payer_id": 2, "receiver_id": 1, "amount": Decimal("50.00")} in payments
    assert {"payer_id": 3, "receiver_id": 1, "amount": Decimal("50.00")} in payments


def test_empty_balances():
    assert CalculationService.calculate_min_cash_flow({}) == []


def test_all_zero_balances():
    balances = {
        1: Decimal("0.00"),
        2: Decimal("0.00"),
    }
    assert CalculationService.calculate_min_cash_flow(balances) == []


def test_verify_settlement_success():
    balances = {
        1: Decimal("100.00"),
        2: Decimal("-100.00"),
    }

    payments = CalculationService.calculate_min_cash_flow(balances)

    assert CalculationService.verify_settlement(balances, payments) is True


def test_calculate_settlement_count():
    balances = {
        1: Decimal("100.00"),
        2: Decimal("-50.00"),
        3: Decimal("-50.00"),
    }

    count = CalculationService.calculate_settlement_count(balances)

    assert count == 2
