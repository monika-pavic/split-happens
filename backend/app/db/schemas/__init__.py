# Import Declarative Base
from app.db.config import Base

# Import all SQLAlchemy Classes (Tables)
from .categories import Category
from .debits import Debit
from .groups import Group
from .transactions import Transaction
from .users import User