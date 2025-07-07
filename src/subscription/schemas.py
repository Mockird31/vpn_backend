from pydantic import BaseModel
from enum import StrEnum, IntEnum
from user.schemas import CreateUserRequest, User
import datetime


class SubscriptionType(IntEnum):
    MINIMUM = 200  # 1 month
    MEDIUM = 300  # 3 month
    MAXIMUM = 400  # 6 month


class CreateSubscriptionRequest(BaseModel):
    type: SubscriptionType
    userData: CreateUserRequest



class GetSubscriptionRequest(BaseModel):
    telegram_id: int


class SubscriptionResponse(BaseModel):
    start: datetime.datetime
    end: datetime.datetime
    type: SubscriptionType
    user: User

    @staticmethod
    def create_response(request: CreateSubscriptionRequest, start: datetime.datetime, end: datetime.datetime, user_id: int):
        new_user = User(
            id=user_id,
            username=request.userData.username,
            telegram_id=request.userData.telegram_id
        )
        new_response = SubscriptionResponse(
            start=start,
            end=end,
            type=request.type,
            user=new_user
        )
        return new_response
    
    @staticmethod
    def create_response_by_get(request: GetSubscriptionRequest, start: datetime.datetime, end: datetime.datetime, user_id: int, username: str, type: SubscriptionType):
        new_user = User(
            id = user_id,
            username=username,
            telegram_id=request.telegram_id
        )
        new_response = SubscriptionResponse(
            start=start,
            end=end,
            type=type,
            user=new_user,
        )
        return new_response