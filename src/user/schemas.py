from pydantic import BaseModel, Field


class CreateUserRequest(BaseModel):
    username: str
    telegram_id: int


class User(BaseModel):
    id: int = Field(exclude=True)
    username: str
    telegram_id: int
