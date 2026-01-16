from sqlalchemy.orm import selectinload

from backend.app.db.session import get_db_session
from app.models.transaction_model import Transaction
from app.services.settlement_service import SettlementService
from app.services.split_service import build_equal_split_debits

def run():
    db = next(get_db_session())

    # 1) Testdaten anlegen (User-IDs müssen in users existieren!)
    payer_id = 1
    participants = [1, 2, 3, 4]
    total_amount = 40.0

    debits = build_equal_split_debits(total_amount=total_amount, participant_ids=participants)

    tx = Transaction(
        user_id=payer_id,
        amount=total_amount,
        debits=debits,
    )

    db.add(tx)
    db.commit()

    # 2) Echte Transactions + Debits aus DB laden
    transactions = (
        db.query(Transaction)
        .options(selectinload(Transaction.debits))
        .all()
    )

    # 3) Settlement rechnen
    payments = SettlementService().calculate_settlements(transactions)

    print("\n=== ORM Settlement Test ===")
    for p in payments:
        print(p)

    db.close()

if __name__ == "__main__":
    run()
