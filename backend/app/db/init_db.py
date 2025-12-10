from db.session import engine
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from db.schemas.base import Base

def init_db():
    Base.metadata.create_all(bind=engine)