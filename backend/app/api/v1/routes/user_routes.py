from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.settings import get_config
from models.user_model import UserCreate, UserUpdate
from db.session import get_db_session
from jose import jwt
from models import UserResponse
from services import UserService
from exceptions import DatabaseOperationException, UserNotFoundException, UserAlreadyExistsException,  FailedToGetUsersException
from auth.jwt_bearer import validate_jwt_user
from fastapi.security import OAuth2PasswordBearer
from auth.jwt_handler import decode_token

cfg = get_config()
router = APIRouter(prefix="/users")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{cfg.API_VERSION_PATH}/auth/login")

@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session),
                  current_user_id: int = Depends(validate_jwt_user)) -> list[UserResponse]:
  
    service = UserService(db)
    try:
        
        users = service.get_all_users()
    #except APIServiceException as e:
    #   raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve users from database") from e

    if not users:
        raise HTTPException(status_code=404, detail="No users found")

    return users

@router.get("/me", response_model=UserResponse)
def get_user_me(current_user_id : int = Depends(validate_jwt_user), db: Session = Depends(get_db_session)):
    service = UserService(db)
    try:
        return service.get_user_by_id(current_user_id)
    except UserNotFoundException:
        raise HTTPException(status_code=404, detail="User not found")


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, current_user_id : int = Depends(validate_jwt_user), db: Session = Depends(get_db_session) ):
    service = UserService(db)
    try:
        return service.get_user_by_id(user_id)
    except UserNotFoundException:
        raise HTTPException(status_code=404, detail="User not found")

@router.post("/create", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session), 
                current_user_id: int = Depends(validate_jwt_user)):
    service = UserService(db)
    try:
        return service.create_new_user(user_data)
    
    except UserAlreadyExistsException:
        raise HTTPException(status_code=409, detail="User with this email already exists")

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to create user")


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db_session),
    current_user_id: int = Depends(validate_jwt_user)
):
    service = UserService(db)
    try:
        return service.update_user(user_id, user_data)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to update user")





@router.delete("/{user_id}", status_code=204)
def delete_user( user_id: int, db: Session = Depends(get_db_session),
                current_user_id: int = Depends(validate_jwt_user)):
    service = UserService(db)

    try:
        service.delete_user(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to delete user")

