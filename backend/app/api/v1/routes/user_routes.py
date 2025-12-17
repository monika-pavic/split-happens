from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import UserResponse
from services import UserService
from exceptions import APIServiceException, DatabaseOperationException


router = APIRouter(prefix="/users")

@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session)) -> list[UserResponse]:
    # Create service instance
    service = UserService(db)
    try:
        # Call service method to get all categories
        users = service.get_all_user()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve categories from database") from e

    if not users:
        raise HTTPException(status_code=404, detail="No categories found")

    return users
