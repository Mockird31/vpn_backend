from subscription.schemas import CreateSubscriptionRequest, SubscriptionType, SubscriptionResponse, GetSubscriptionRequest
from user.usecase import UserUsecase
from subscription.repository import SubscriptionRepository
import exceptions.exceptions as exc
import datetime


def calculate_end_subscription(curr_time: datetime.datetime, type: SubscriptionType) -> datetime.datetime:
    if type == SubscriptionType.MAXIMUM:
        duration = datetime.timedelta(days=180)
    elif type == SubscriptionType.MEDIUM:
        duration = datetime.timedelta(days=90)
    else:
        duration = datetime.timedelta(days=30)
    return curr_time + duration


class SubscriptionUsecase:
    @classmethod
    async def get_subscription(cls, user_id: int) -> tuple[datetime.datetime, datetime.datetime, SubscriptionType]:
        start, end = await SubscriptionRepository.get_subscription_date(user_id)
        type = await SubscriptionRepository.get_subscription_type(user_id)
        return start, end, type

    @classmethod
    async def renew_subscription(cls, user_id: int, type: SubscriptionType) -> tuple[datetime.datetime, datetime.datetime]:
        if user_id is None:
            raise exc.UserNotExist("user id is undefined")
        start, end, old_type = await cls.get_subscription(user_id)
        curr_time = datetime.datetime.now()
        new_end = calculate_end_subscription(curr_time, type)
        if curr_time > end:
            start = curr_time
        try:
            await SubscriptionRepository.update_subscription_time(user_id, start, new_end, type)
        except exc.BaseVPNException as e:
            raise e
        return (start, new_end)

    @classmethod
    async def create_subscription(cls, user_id: int):
        try:
            await SubscriptionRepository.create_subscription(user_id)
        except exc.BaseVPNException as e:
            raise e

    @classmethod
    async def update_subscription_router(cls, request: CreateSubscriptionRequest) -> SubscriptionResponse:
        try:
            user_id = await UserUsecase.get_user_id_by_tg_id(request.userData.telegram_id)
        except exc.UserNotExist:
            user_id = await UserUsecase.create_user(request.userData)
        try:
            start, end = await cls.renew_subscription(user_id, request.type)
        except exc.BaseVPNException as e:
            raise e
        return SubscriptionResponse.create_response(request, start, end, user_id)
    
    @classmethod
    async def get_subscription_router(cls, request: GetSubscriptionRequest) -> SubscriptionResponse:
        try:
            user_id = await UserUsecase.get_user_id_by_tg_id(request.telegram_id)
            start, end, type = await cls.get_subscription(user_id)
        except exc.BaseVPNException as e:
            raise e
        
        username = await UserUsecase.get_username_by_user_id(user_id)

        response = SubscriptionResponse.create_response_by_get(request, start, end, user_id, username, type)

        return response
