from sqlalchemy.orm import Session
from decimal import Decimal
from db.schemas.group_balance import GroupBalance


class BalanceService:
    def __init__(self, db: Session):
        self.db = db

    def _get_or_create_balance(self, group_id: int, user_id: int) -> GroupBalance:
        balance = (
            self.db.query(GroupBalance)
            .filter_by(group_id=group_id, user_id=user_id)
            .first()
        )

        if not balance:
            balance = GroupBalance(
                group_id=group_id,
                user_id=user_id,
                balance=Decimal("0.00"),
            )
            self.db.add(balance)
            self.db.flush()

        return balance

    def add_to_balance(self, group_id: int, user_id: int, amount: Decimal):
        balance = self._get_or_create_balance(group_id, user_id)
        balance.balance = (balance.balance + amount).quantize(Decimal("0.01"))
