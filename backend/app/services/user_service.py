from sqlalchemy.orm import Session
from db.operations.user_operation import UserOperations
from db.schemas.users import User
from models.user_model import UserResponse, UserCreate, UserUpdate
from exceptions import FailedToGetUsersException, UserNotFoundException, DatabaseOperationException, UserAlreadyExistsException, FailedToGetUsersException
from pydantic import ValidationError as PydanticValidationError

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_users(self) -> list[UserResponse]:
        database_users: list[User] = UserOperations.get_all_users(self.db)
        try:
            return [UserResponse.from_orm(u) for u in database_users]
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert database users to response model") from e

    def get_user_by_id(self, user_id: int) -> UserResponse:
        user: User = UserOperations.get_user_by_id(self.db, user_id)
        if not user:
                raise UserNotFoundException(f"User with id {user_id} not found")
        try:
            return UserResponse.from_orm(user)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failes to convert database users to pydantic model") from e


    def create_new_user(self, user_data: UserCreate) -> UserResponse:
        existing_user: User = UserOperations.get_user_by_email(self.db, str(user_data.email))
        if existing_user:
            raise UserAlreadyExistsException("User with that email already exists")
        else:
            try:
                # Overwrite password with it's hash to only save the hash
                user_data.password = user_data.password.hashed()
                print("hash: "+ user_data.password)
                new_user = UserOperations.create_new_user(self.db, user_data)
                return UserResponse.from_orm(new_user)
            
            except PydanticValidationError as e:
                raise FailedToGetUsersException("Failed to conver created user to response model") from e
            
            except Exception as e:
                raise DatabaseOperationException( "Failed to create user") from e
        
    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        updated_user: User = UserOperations.update_user(self.db, user_id, user_data)
        if not updated_user:
            raise UserNotFoundException(f"User with id {user_id} not found")

        try:
            return UserResponse.from_orm(updated_user)
        except PydanticValidationError as e:
            raise FailedToGetUsersException("Failed to convert updated user") from e



    def delete_user(self, user_id: int) -> None:
        deleted: bool = UserOperations.delete_user(self.db, user_id)

        if not deleted:
            raise UserNotFoundException(f"User with id {user_id} not found")
        
    