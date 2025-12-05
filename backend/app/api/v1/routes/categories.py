from fastapi import APIRouter, Depends, HTTPException

from backend.app.db.config import get_db_session
from backend.app.models.categories import CategoryCreate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["Categories"])



@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")

@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/", response_model=CategoryCreate)
def create_category(name: str, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")