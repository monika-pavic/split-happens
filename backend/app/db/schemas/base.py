from sqlalchemy.orm import declarative_base

Base = declarative_base()

# WICHTIG: alle Models hier importieren!
# Diese Datei wird nur dafür benutzt, alles zu registrieren.
from db.schemas.users import User
from db.schemas.groups import Group
from db.schemas.categories import Category
from db.schemas.transactions import Transaction
from db.schemas.debits import Debit
from db.schemas.association_tables import group_members, transaction_groups
