from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.db.config import get_db_session
from backend.app.models.users import UserCreate, UserResponse


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=UserResponse)
def get_user(db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")
#     result = await db.execute(select(User))
#     users = result.scalars().all()
#     return users


@router.get("/{user_id}", response_model=UserResponse)
def get_users(user_id: int, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{user_id}", response_model=list[UserResponse])
def update_user(user_id: int, user_data: UserCreate, db: Session = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{user_id}")
def delete_user(user_id: int, db: AsyncSession = Depends(get_db_session)):
    raise HTTPException(status_code=501, detail="Not implemented")