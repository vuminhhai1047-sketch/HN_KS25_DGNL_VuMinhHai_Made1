
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class RoomtypeModels(Base):
    __tablename__ = "room_types"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)

    rooms = relationship("RoomsModels", back_populates="room_type")
