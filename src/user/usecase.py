from user.repository import UserRepository
from user.schemas import CreateUserRequest

# from subscription.usecase import SubscriptionUsecase

import exceptions.exceptions as exc

class UserUsecase:
    @classmethod
    async def get_user_id_by_tg_id(cls, tg_id: int) -> int | None:
        try:
            user_id = await UserRepository.get_user_id_by_tg_id(tg_id)
        except exc.BaseVPNException as e:
            raise e
        return user_id
    
    @classmethod
    async def get_username_by_user_id(cls, user_id: int) -> str:
        try:
            username = await UserRepository.get_username_by_user_id(user_id)
        except exc.BaseVPNException as e:
            raise e
        return username

    @classmethod
    async def create_user(cls, userData: CreateUserRequest) -> int:

        from subscription.repository import SubscriptionRepository

        user_id = await UserRepository.create_user(userData)
        await SubscriptionRepository.create_subscription(user_id)
        return user_id
    
