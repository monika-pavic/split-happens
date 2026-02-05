from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import CategoryResponse
from services import CategoryService
#from auth.jwt_bearer import validate_jwt_user


router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=list[CategoryResponse])
def get_all_categories(db: Session = Depends(get_db_session)) -> list[CategoryResponse]:
    # Create service instance
    service = CategoryService(db)
    categories = service.get_all_categories()

    if not categories:
        raise HTTPException(status_code=404, detail="No categories found")

    return categories