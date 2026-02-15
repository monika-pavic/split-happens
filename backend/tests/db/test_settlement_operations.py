from decimal import Decimal

from app.db.operations import (
    UserOperations,
    GroupOperations,
    SettlementOperations,
)
from app.models import UserCreate, GroupCreate, SettlementCreate
from app.exceptions import EntityNotFound


def create_user_and_group(db):
    user = UserOperations(db).create_new_user(
        UserCreate(
            username="u1",
            email="u1@test.com",
            password="Password1!",
            firstname="U",
            lastname="One",
        )
    )

    group = GroupOperations(db).create_new_group(
        GroupCreate(
            title="Test Group",
            owner_id=user.id,
            group_members=[user.email],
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
            amount=Decimal("50.00"),
        )
    )

    assert settlement.id is not None


def test_get_settlement_by_id(db):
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
            amount=Decimal("10.00"),
        )
    )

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
            amount=Decimal("10.00"),
        )
    )

    paid = ops.mark_settlement_paid(settlement.id)
    assert paid.is_paid is True
