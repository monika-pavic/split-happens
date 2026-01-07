from db.session import engine
from db.seed import seed_database, seed_groups
import db.schemas.base as schema
from sqlalchemy.orm import Session


def init_db(session: Session) -> None | Exception:
    schema.Base.metadata.create_all(bind=engine)
    seed_database(session)
    seed_groups(session)
