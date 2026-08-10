from pydantic import BaseModel, ConfigDict

class RoomTypeCreate(BaseModel):
    name: str

class RoomTypeResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)

