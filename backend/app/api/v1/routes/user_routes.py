from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.user_model import UserCreate, UserUpdate
from db.session import get_db_session
from models import UserResponse
from services import UserService
from auth.jwt_bearer import validate_jwt_user
router = APIRouter(prefix="/users",dependencies=[Depends(validate_jwt_user)])

@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session)) -> list[UserResponse]:
    service = UserService(db)
    users = service.get_all_users()

    if not users:
        raise HTTPException(status_code=404, detail="No users found")

    return users

@router.get("/me", response_model=UserResponse)
def get_user_me(db: Session = Depends(get_db_session), user_id: int = Depends(validate_jwt_user)):
    service = UserService(db)
    return service.get_user_by_id(user_id)


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db_session) ):
    service = UserService(db)
    return service.get_user_by_id(user_id)

@router.post("/create", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session)):
    service = UserService(db)
    return service.create_new_user(user_data)


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db_session)
):
    service = UserService(db)
    return service.update_user(user_id, user_data)





@router.delete("/{user_id}", status_code=204)
def delete_user( user_id: int, db: Session = Depends(get_db_session)):
    service = UserService(db)
    service.delete_user(user_id)