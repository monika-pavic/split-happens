from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import CategoryResponse
from services import CategoryService
from exceptions import APIServiceException, DatabaseOperationException, CategoryNotFoundException
#from auth.jwt_bearer import validate_jwt_user


router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=list[CategoryResponse])
def get_all_categories(db: Session = Depends(get_db_session)) -> list[CategoryResponse]:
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

@router.get("/{category_id}", response_model=CategoryResponse)
def get_category_by_id(category_id: int, db: Session = Depends(get_db_session)) -> CategoryResponse:
    service = CategoryService(db)

    try:
        category = service.get_category_by_id(category_id)
    except CategoryNotFoundException:
        raise HTTPException(status_code=404, detail="Category not found")
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve category from database"
        ) from e

    return category