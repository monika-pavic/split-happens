from sqlalchemy.orm import Session
from db.operations.debit_operation import DebitOperations

class DebitService:
    def __init__(self, db: Session, debits: DebitOperations | None = None):
        self.db = db
        self.debits = debits or DebitOperations(db)

