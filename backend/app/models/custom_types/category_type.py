from enum import Enum

class CategoryType(str, Enum):
    """Expense category enumeration for transaction classification.
    
    Defines all available expense categories: Food, Groceries, Transport,
    Travel, Activities, Shopping, Bills, Other."""
    Food = "food"
    Groceries = "groceries"
    Transport = "transport"
    Travel = "travel"
    Activities = "activities"
    Shopping = "shopping"
    Bills = "bills"
    Other = "other"