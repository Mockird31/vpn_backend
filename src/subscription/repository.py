from sqlalchemy import select, update
from db.database import DBConnection
from db.models import SubscriptionORM
import exceptions.exceptions as exc
from subscription.schemas import SubscriptionType
import datetime

def convert_subscription_str_to_type(type: str) -> SubscriptionType:
    if type == "MINIMUM":
        return SubscriptionType.MINIMUM
    elif type == "MEDIUM":
        return SubscriptionType.MEDIUM
    return SubscriptionType.MAXIMUM

def convert_subscription_type_to_str(type: SubscriptionType) -> str:
    if type == SubscriptionType.MINIMUM:
        return "MINIMUM"
    elif type == SubscriptionType.MEDIUM:
        return "MEDIUM"
    return "MAXIMUM" 

def convert_subscription_int_to_type(type_int: int) -> SubscriptionType:
    if type_int == 200:
        return SubscriptionType.MINIMUM
    elif type_int == 300:
        return SubscriptionType.MEDIUM
    elif type_int == 400:
        return SubscriptionType.MAXIMUM
    else:
        return SubscriptionType.MINIMUM 
    
class SubscriptionRepository:
    @classmethod
    async def get_subscription_date(cls, user_id: int) -> tuple[datetime.datetime, datetime.datetime]:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(SubscriptionORM.start, SubscriptionORM.end).where(SubscriptionORM.user_id == user_id)
            result = await session.execute(stmt)
            
            subscription_data = result.one_or_none()

            if subscription_data is None:
                raise exc.SubscriptionNotExist(f"subscription for user with id: {user_id} doesn't exist")
            
            start, end = subscription_data
            return start, end
        
    @classmethod
    async def get_subscription_type(cls, user_id: int) -> SubscriptionType:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(SubscriptionORM.type).where(SubscriptionORM.user_id == user_id)
            result = await session.execute(stmt)

            subscription_type_str = result.scalar_one_or_none()
            if subscription_type_str is None:
                raise exc.SubscriptionNotExist(f"subscription for user with id: {user_id} doesn't exist")

            return convert_subscription_str_to_type(subscription_type_str)
    
    @classmethod
    async def update_subscription_time(cls, user_id: int, start: datetime.datetime, end: datetime.datetime, type: SubscriptionType):
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = update(SubscriptionORM).where(SubscriptionORM.user_id == user_id).values(
                start=start, 
                end=end, 
                type=convert_subscription_type_to_str(type)
            )
            result = await session.execute(stmt)

            if result.rowcount == 0:
                raise exc.SubscriptionNotExist(f"failed to upload subscription duration (user id: {user_id})")
            
            await session.commit()
    
    @classmethod
    async def create_subscription(cls, user_id: int) -> int:
        conn = DBConnection()
        async with conn.get_session() as session:
            kwargs = {
                "type": "MINIMUM",
                "user_id": user_id,
                "start": datetime.datetime.now() - datetime.timedelta(minutes=1),
                "end": datetime.datetime.now() - datetime.timedelta(minutes=1),
            }
            req = SubscriptionORM(**kwargs)
            session.add(req)
            await session.commit()
            return req.id
