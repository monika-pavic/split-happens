from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.session import get_db_session
from models import GroupBase
from services import GroupService
from exceptions import APIServiceException, DatabaseOperationException


router = APIRouter(prefix="/groups")

@router.get("/", response_model=list[GroupBase])
def get_all_groups(db: Session = Depends(get_db_session)) -> list[GroupBase]:
    # Create service instance
    service = GroupService(db)
    try:
        # Call service method to get all categories
        groups = service.get_all_groups()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve groups from database") from e

    if not groups:
        raise HTTPException(status_code=404, detail="No groups found")

    return groups
