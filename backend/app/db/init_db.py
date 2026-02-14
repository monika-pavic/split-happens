from app.db.session import engine
from app.db.seed import seed_database
import app.db.schemas.base as schema
from sqlalchemy.orm import Session
from app.db.schemas.balance import Balance



def init_db(session: Session) -> None | Exception:
    schema.Base.metadata.create_all(bind=engine)
    seed_database(session)
