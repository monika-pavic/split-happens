from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.db.operations.user_operation import UserOperations
from backend.app.models.user_model import UserCreate
from db.session import get_db_session
from models import UserResponse
from services import UserService
from exceptions import APIServiceException, DatabaseOperationException, UserNotFoundException, UserAlreadyExistsException,  FailedToConvertUsersException
from pydantic import ValidationError as PydanticValidationError



router = APIRouter(prefix="/users")

@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db_session)) -> list[UserResponse]:
  
    service = UserService(db)
    try:
        
        users = service.get_all_user()
    except APIServiceException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except DatabaseOperationException as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve users from database") from e

    if not users:
        raise HTTPException(status_code=404, detail="No users found")

    return users


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db_session)):
    service = UserService(db)
    try:
        return service.get_user_by_id(user_id)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail="User not found")

@router.post("/", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session)):
    service = UserService(db)
    try:
        return service.create_new_user(user_data)
    
    except UserAlreadyExistsException as e:
        raise HTTPException(status_code=409, detail="User with this email already exists")

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to create user")

    except FailedToConvertUsersException as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{user_id}", response_model=UserResponse)
def update_user(self, user_id: int, user_data: UserCreate) -> UserResponse:
    user = UserOperations.get_user_by_id(self.db, user_id)

    if not user:
        raise UserNotFoundException(f"User with id {user_id} not found")

    user.name = user_data.name
    user.email = user_data.email
    user.password = user_data.password

    try:
        self.db.commit()
        self.db.refresh(user)
        return UserResponse.from_orm(user)

    except PydanticValidationError as e:
        raise FailedToConvertUsersException("Failed to convert updated user to response model") from e

    except Exception as e:
        raise DatabaseOperationException("Failed to update user") from e



@router.delete("/{user_id}", status_code=204)
def delete_user( user_id: int, db: Session = Depends(get_db_session)):
    service = UserService(db)

    try:
        service.delete_user(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except DatabaseOperationException:
        raise HTTPException(status_code=500, detail="Failed to delete user")

