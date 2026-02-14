import pytest
from decimal import Decimal
from datetime import date

from app.db.operations.settlement_operations import SettlementOperations
from app.db.operations.user_operation import UserOperations
from app.db.operations.group_operations import GroupOperations
from app.models.user_model import UserCreate
from app.models.group_model import GroupCreate
from app.models.settlement_model import SettlementCreate
from app.exceptions import EntityNotFound


def create_user_and_group(db):
    user_ops = UserOperations(db)
    group_ops = GroupOperations(db)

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
            title="TestGroup",
            password="1234",
            group_members=[],
        )
    )

    return user, group


def test_create_settlement(db):
    user, group = create_user_and_group(db)
    ops = SettlementOperations(db)

    settlement = ops.create_settlement(
        SettlementCreate(
            group_id=group.id,
            payer_id=user.id,
            receiver_id=user.id,
            amount=Decimal("10.00"),
        )
    )

    db.commit()

    assert settlement.id is not None
    assert settlement.amount == Decimal("10.00")
    assert settlement.is_paid is False


def test_get_settlement_by_id(db):
    user, group = create_user_and_group(db)
    ops = SettlementOperations(db)

    settlement = ops.create_settlement(
        SettlementCreate(
            group_id=group.id,
            payer_id=user.id,
            receiver_id=user.id,
            amount=Decimal("20.00"),
        )
    )

    db.commit()

    fetched = ops.get_settlement_by_id(settlement.id)
    assert fetched.id == settlement.id


def test_get_settlements_for_group(db):
    user, group = create_user_and_group(db)
    ops = SettlementOperations(db)

    ops.create_settlement(
        SettlementCreate(
            group_id=group.id,
            payer_id=user.id,
            receiver_id=user.id,
            amount=Decimal("15.00"),
        )
    )

    db.commit()

    settlements = ops.get_settlements_for_group(group.id)
    assert len(settlements) == 1


def test_mark_settlement_paid(db):
    user, group = create_user_and_group(db)
    ops = SettlementOperations(db)

    settlement = ops.create_settlement(
        SettlementCreate(
            group_id=group.id,
            payer_id=user.id,
            receiver_id=user.id,
            amount=Decimal("30.00"),
        )
    )

    db.commit()

    updated = ops.mark_settlement_paid(settlement.id)
    db.commit()

    assert updated.is_paid is True
    assert updated.date_paid is not None


def test_delete_settlement(db):
    user, group = create_user_and_group(db)
    ops = SettlementOperations(db)

    settlement = ops.create_settlement(
        SettlementCreate(
            group_id=group.id,
            payer_id=user.id,
            receiver_id=user.id,
            amount=Decimal("50.00"),
        )
    )

    db.commit()

    ops.delete_settlement(settlement.id)
    db.commit()

    with pytest.raises(EntityNotFound):
        ops.get_settlement_by_id(settlement.id)
