from enum import Enum

class CategoryType(str, Enum):
    Food = "food"
    Groceries = "groceries"
    Transport = "transport"
    Travel = "travel"
    Activities = "activities"
    Shopping = "shopping"
    Bills = "bills"
    Other = "other"
