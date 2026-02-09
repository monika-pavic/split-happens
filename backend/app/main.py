import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from db.init_db import init_db
from db.session import get_db_session
from api.v1.routes.user_routes import router as user_router
from api.v1.routes.authentication_routes import router as authentication_router
from api.v1.routes.expense_routes import router as expense_router
from api.v1.routes.transaction_routes import router as transaction_router
from api.v1.routes.group_routes import router as group_router
<<<<<<< HEAD
from exceptions.handlers import register_exception_handlers

from sqlalchemy.orm import selectinload
=======
from core.logging import configure_logging
from core.settings import get_config
>>>>>>> dev


<<<<<<< HEAD
register_exception_handlers(app)

@app.on_event("startup")
def startup() -> None:
    db_gen = get_db_session()
    try:
        db = next(db_gen)
        init_db(db)
    except Exception:
        # Let global exception handler/logging handle details; avoid noisy prints.
        raise
    finally:
        db_gen.close()
=======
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


>>>>>>> dev

app.include_router(
    prefix="/api/v1",
    router=authentication_router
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
    router=user_router
)

if __name__ == "__main__":
    
    uvicorn.run(app, host="127.0.0.1", port=8000)
