from sqlalchemy import select
import exceptions.exceptions as exc

from db.database import DBConnection
from db.models import ProtocolORM



class ProtocolRepository:
    @classmethod
    async def create_protocol(cls, protocol:str, user_protocol_id: int, user_id: int) -> int: 
        conn = DBConnection()
        async with conn.get_session() as session:
            kwargs = {
                "protocol": protocol,
                "user_protocol_id": user_protocol_id,
                "user_id": user_id
            }
            req = ProtocolORM(**kwargs)
            session.add(req)
            await session.commit()
            return req.id

    @classmethod
    async def get_protocol_by_user_id(cls, user_id: int) -> ProtocolORM:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(ProtocolORM).where(ProtocolORM.user_id == user_id)
            result = await session.execute(stmt)

            try:
                protocol = result.one()
            except Exception as e:
                raise e

            return protocol
        
    @classmethod
    async def get_protocol_by_user_protocol_id(cls, user_protocol_id: int) -> ProtocolORM:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(ProtocolORM).where(ProtocolORM.user_protocol_id == user_protocol_id)
            result = await session.execute(stmt)

            try:
                protocol = result.one()
            except Exception as e:
                raise e

            return protocol
        
    @classmethod
    async def get_protocol_by_id(cls, protocol_id: int) -> ProtocolORM:
        conn = DBConnection()
        async with conn.get_session() as session:
            stmt = select(ProtocolORM).where(ProtocolORM.id == protocol_id)
            result = await session.execute(stmt)

            try:
                protocol = result.one()
            except Exception as e:
                raise e

            return protocol
        
    
        
            
