from fastapi import APIRouter, status
from schemas import UserRead, UserCreate
from models import User
from .dependecies import GetCRUD, GetUserByID

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/",
    response_model=list[UserRead],
)
def get_users(crud: GetCRUD) -> list[User]:
    return crud.get_users()


@router.post(
    "/",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
def create_user(user_create: UserCreate, crud: GetCRUD) -> User:
    return crud.create_user(user_create=user_create)


@router.get(
    "/{user_id}",
    response_model=UserRead,
)
def get_user_by_id(user: GetUserByID) -> User:
    return user
