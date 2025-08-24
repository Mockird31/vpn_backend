from protocol.repository import ProtocolRepository
from protocol.schemas import ProtocolResponse

class ProtocolUsecase:
    @classmethod
    async def create_protocol(cls, protocol: str, user_protocol_id: int, user_id: int) -> int:
        protocol_id = await ProtocolRepository.create_protocol(protocol, user_protocol_id, user_id)
        return protocol_id
    
    @classmethod
    async def get_protocol_by_user_id(cls, user_id: int) -> ProtocolResponse:
        try:
            protocol = await ProtocolRepository.get_protocol_by_user_id(user_id)
        except Exception as e:
            raise e
        return ProtocolResponse(
            id = protocol.id,
            protocol = protocol.protocol,
            user_protocol_id=protocol.user_protocol_id,
            user_id=protocol.user_id
        )
    
    @classmethod
    async def get_protocol_by_user_protocol_id(cls, user_protocol_id: int) -> ProtocolResponse:
        try:
            protocol = await ProtocolRepository.get_protocol_by_user_protocol_id(user_protocol_id)
        except Exception as e:
            raise e
        return ProtocolResponse(
            id = protocol.id,
            protocol = protocol.protocol,
            user_protocol_id=protocol.user_protocol_id,
            user_id=protocol.user_id
        )
    
    @classmethod
    async def get_protocol_by_id(cls, protocol_id: int) -> ProtocolResponse:
        try:
            protocol = await ProtocolRepository.get_protocol_by_id(protocol_id)
        except Exception as e:
            raise e
        return ProtocolResponse(
            id = protocol.id,
            protocol = protocol.protocol,
            user_protocol_id=protocol.user_protocol_id,
            user_id=protocol.user_id
        )
    