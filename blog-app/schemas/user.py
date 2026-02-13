from pydantic import (
    BaseModel,
    EmailStr,
    constr,
)


class UserBase(BaseModel):
    username: str
    email: str | None
    full_name: str


class UserCreate(UserBase):
    username: constr(min_length=3, max_length=30)
    email: EmailStr | None = None
    full_name: constr(min_length=2, max_length=70)


class UserRead(UserBase):
    id: int
