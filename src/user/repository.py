from sqlalchemy import select
import exceptions.exceptions as exc
from user.schemas import CreateUserRequest

from user.schemas import User
from db.database import DBConnection
from db.models import UserORM # изменено

class UserRepository:
    @classmethod
    async def get_user_id_by_tg_id(cls, tg_id: int) -> int:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(UserORM.id).where(UserORM.telegram_id == tg_id)
            result = await session.execute(stmt)
            user_id = result.scalar_one_or_none()

            if user_id is None:
                raise exc.UserNotExist(f"User with {tg_id} doesn't exist")
            
            return user_id
            
    @classmethod
    async def create_user(cls, userData: CreateUserRequest) -> int:
        conn = DBConnection()
        async with conn.get_session() as session:
            user_dict = userData.model_dump()

            user = UserORM(**user_dict)
            session.add(user)
            # await session.flush()
            await session.commit()
            return user.id
        
    @classmethod
    async def get_username_by_user_id(cls, user_id: int) -> str:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(UserORM.username).where(UserORM.id == user_id)
            result = await session.execute(stmt)
            username = result.scalar_one()

            return username
    


            