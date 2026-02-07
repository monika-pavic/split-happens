from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
#from auth.jwt_bearer import validate_jwt_user
from db.session import get_db_session
from models import UserResponse, UserCreate, BearerToken
from services import AuthenticationService, UserService
from typing import Any
router = APIRouter(prefix="/auth")


@router.post("/login", response_model=BearerToken)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db_session)) -> Any:
    """
    OAuth2 compatible token login, returns an access token
    """
    service = AuthenticationService(db)
    return service.authenticate_user(form_data)

@router.post("/register", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db_session)):
    service = UserService(db)
    return service.create_new_user(user_data)

