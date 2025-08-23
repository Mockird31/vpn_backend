from sqlalchemy import select
import exceptions.exceptions as exc

from db.database import DBConnection
from db.models import ProtocolORM



class ProtocolRepository:
    @classmethod
    async def create_protocol(cls, protocol_data):
        async with DBConnection() as conn:
            new_protocol = ProtocolORM(**protocol_data)
            conn.add(new_protocol)
            await conn.commit()
            await conn.refresh(new_protocol)
            return new_protocol

    @classmethod
    async def get_protocol(cls, protocol_id):
        async with DBConnection() as conn:
            stmt = select(ProtocolORM).where(ProtocolORM.id == protocol_id)
            result = await conn.execute(stmt)
            return result.scalars().first()
