from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import CategoryBase
from services import CategoryService
from exceptions import APIServiceException, DatabaseOperationException


router = APIRouter(prefix="/categories")

@router.get("/all", response_model=list[CategoryBase])
def get_all_categories(db: Session = Depends(get_db_session)) -> list[CategoryBase]:
    # Create service instance
    service = CategoryService(db)
    try:
        # Call service method to get all categories
        categories = service.get_all_categories()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve categories from database") from e

    if not categories:
        raise HTTPException(status_code=404, detail="No categories found")

    return categories
