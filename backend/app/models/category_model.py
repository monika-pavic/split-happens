from pydantic import BaseModel

from .custom_types import CategoryType

class CategoryBase(BaseModel):
    """Expense category reference data model.
    
    Immutable reference table for categorizing transactions (e.g., Food, Travel).
    Used throughout the system for transaction categorization and filtering."""
    name: CategoryType

    class Config:
        from_attributes = True
        validate_by_name = True

class CategoryResponse(CategoryBase):
    """Category response sent to API clients.
    
    Simple category information with name used for display and transaction categorization."""
    pass
