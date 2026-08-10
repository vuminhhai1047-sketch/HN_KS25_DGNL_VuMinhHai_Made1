
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from schemas.room_type_schemas import RoomTypeResponse

class RoomCreate(BaseModel):
    room_no: str = Field(..., min_length=2, max_length=100)
    price: float = Field(..., gt=0)
    room_type_id: int


class RoomResponse(BaseModel):
    id: int
    room_no: str
    price: float
    room_type_id: int
    roomtype: Optional[RoomTypeResponse] = None

    model_config = ConfigDict(from_attributes=True)
