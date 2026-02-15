from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.settings import get_config

cfg = get_config()
engine = create_engine(cfg.DATABASE_URL, echo=False, future=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db_session():
    """
    FastAPI dependency that provides a SQLAlchemy session for each request.
    
    Behavior:
    - On successful request: auto-commits all changes (flush -> commit)
    - On error/exception: auto-rollbacks to prevent partial state in DB
    - Always closes session in finally block
    
    Without explicit commit here, all db.flush() calls in services would be lost
    when the session closes. This was causing balances/settlements to not be persisted.
    """
    db = SessionLocal()
    try:
        yield db
        # Commit all pending changes after route handler completes successfully
        db.commit()
    except Exception:
        # On any exception, rollback all pending changes to maintain consistency
        db.rollback()
        raise
    finally:
        # Always close the session, whether commit/rollback happened
        db.close()
