

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class RoomsModels(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    room_no = Column(String(10), unique=True, nullable=False)
    price = Column(Float, nullable=False)

    room_type_id = Column(Integer, ForeignKey("room_types.id"), nullable=False)

    room_type = relationship("RoomtypeModels", back_populates="rooms")
