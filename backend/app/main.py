import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.init_db import init_db
from app.db.session import get_db_session
from api.v1.routes.user_routes import router as user_router
from api.v1.routes.authentication_routes import router as authentication_router
from api.v1.routes.category_routes import router as  category_router
from api.v1.routes.transaction_routes import router as transaction_router
from api.v1.routes.group_routes import router as group_router
from api.v1.routes.settlement_routes import router as settlement_router
from app.core.logging import configure_logging
from app.core.settings import get_config


ml_models = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = next(get_db_session())
    try:
        init_db(db)
        yield
    finally:
        db.close()


cfg = get_config()
configure_logging(cfg)

app = FastAPI(lifespan=lifespan)



app.include_router(
    prefix="/api/v1",
    router=authentication_router
)

app.include_router(
    prefix="/api/v1",
    router=category_router
)
app.include_router(
    prefix="/api/v1",
    router=transaction_router
)

app.include_router(
    prefix="/api/v1",
    router=group_router
)

app.include_router(
    prefix="/api/v1",
    router=settlement_router
)

app.include_router(
    prefix="/api/v1",
    router=user_router
)

if __name__ == "__main__":

    uvicorn.run(app, host="127.0.0.1", port=8000)
