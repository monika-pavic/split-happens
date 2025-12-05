from fastapi import FastAPI
from backend.app.api.v1.routes import debit_router
from backend.app.api.v1.routes import users_router
from backend.app.api.v1.routes import categories_router
from backend.app.api.v1.routes import groups_router
from backend.app.api.v1.routes import transactions_router
app = FastAPI()

api_prefix: str = "/api/v1/routes"
app.include_router(debit_router, prefix=api_prefix)
app.include_router(users_router, prefix=api_prefix)
app.include_router(categories_router, prefix=api_prefix)
app.include_router(groups_router, prefix=api_prefix)
app.include_router(transactions_router, prefix=api_prefix)

