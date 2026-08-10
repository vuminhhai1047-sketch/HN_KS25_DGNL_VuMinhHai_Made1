

from typing import List, Optional
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from database import get_db
from schemas.room import RoomTypeCreate, RoomTypeResponse
from services.rooms_service import ProductService


router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

@router.get("", response_model=List[RoomResponse], status_code=status.HTTP_200_OK)
def get_rooms(
    room_type_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return RoomService.get_rooms(db=db, room_type_id= room_type_id, search=search)


@router.post("", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(
    room_in: RoomCreate, 
    db: Session = Depends(get_db)
):
    return RoomService.create_product(db=db, room_in= room_in)

