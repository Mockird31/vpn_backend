from dataclasses import dataclass
from pydantic import BaseModel

@dataclass
class ProtocolResponse(BaseModel):
    id: int
    protocol: str
    user_protocol_id: int
    user_id: int