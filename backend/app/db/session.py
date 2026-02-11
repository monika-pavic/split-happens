from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from core.settings import get_config

cfg = get_config()
engine = create_engine(cfg.DATABASE_URL, echo=False, future=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db_session():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
