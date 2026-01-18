import uvicorn
from fastapi import FastAPI
from db.init_db import init_db
from db.session import get_db_session
from api.v1.routes.debit_routes import router as debit_router
from api.v1.routes.user_routes import router as user_router
from api.v1.routes.expense_routes import router as expense_router
from api.v1.routes.transaction_routes import router as transaction_router

from sqlalchemy.orm import selectinload

from models.transaction_model import Transaction_Calculation
from services.settlement_service import SettlementService
from services.split_service import build_equal_split_debits

# 1) Testdaten
from backend.app.services.debit_calculator import DebitService
from decimal import Decimal

mytransaction = Transaction_Calculation(
    user_id=1,
    amount=Decimal("90.30"),
    group_id=1,
    transaction_participants=[1, 2, 3],
    transaction_id=1
)

myservice = DebitService()
result = myservice.calculate_settlements(mytransaction)

for r in result:
    print(r)
# app = FastAPI()

# @app.on_event("startup")
# def startup() -> None:
#     try:
#         db = next(get_db_session())
#         init_db(db)
#     except Exception as e:
#         print(f"Failed to initialize database: {e}")
#     finally:
#         db.close()

# app.include_router(
#     prefix="/api/v1",
#     router=user_router
# )
# app.include_router(
#     prefix="/api/v1",
#     router=transaction_router
# )
# app.include_router(
#     prefix="/api/v1",
#     router=expense_router,
# )

# if __name__ == "__main__":
    
#     uvicorn.run(app, host="127.0.0.1", port=8000)
