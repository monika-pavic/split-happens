from db.schemas.transactions import Transaction
from services.split_service import build_equal_split_debits
from services.settlement_service import SettlementService


def create_expense_and_calculate_settlement(
    *,
    db,
    payer_id: int,
    participant_ids: list[int],
    total_amount: float,
    purpose: str,
    category_id: int,
    date,
):
    # calculate
    debits = build_equal_split_debits(
        total_amount=total_amount,
        participant_ids=participant_ids,
    )

    # save
    transaction = Transaction(
        user_id=payer_id,
        amount=total_amount,
        purpose=purpose,
        category_id=category_id,
        date=date,
        debits=debits,
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    # Settlement important transactions
    transactions = (
        db.query(Transaction)
        .filter(Transaction.id == transaction.id)
        .all()
    )

    # start algorithm
    payments = SettlementService().calculate_settlements(transactions)

    return {
        "transaction": transaction,
        "payments": payments,
    }
