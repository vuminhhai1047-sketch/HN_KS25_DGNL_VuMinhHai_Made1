

from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from models.rooms import RoomsModels
from models.room_types import RoomtypeModels
from schemas.room_schemas import RoomCreate 

class ProductService:
    @staticmethod
    def get_rooms(db: Session, room_type_id: Optional[int] = None, search: Optional[str] = None) -> List[RoomsModelsModel]:
        query = db.query(RoomsModels).options(joinedload(RoomsModels.room_type))
        if category_id is not None:
            query = query.filter(RoomsModels.room_type_id == room_type_id)
        if search:
            query = query.filter(RoomsModels.name.ilike(f"%{search}%"))
        return query.all()

    @staticmethod
    def create_product(db: Session, room_in: RoomCreate) -> RoomsModels:
        existing_room = db.query(RoomsModels).filter(RoomsModels.room_no == room_in.room_no).first()
        if existing_room:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Số phòng với mã '{room_in.room_no}' đã tồn tại."
            )

        room_type = db.query(RoomtypeModelsModel).filter(RoomtypeModelsModel.id == room_in.room_type_id).first()
        if not room_type:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Danh mục với ID {room_in.room_type_id} không tồn tại."
            )

        new_room = ProductModel(**room_in.model_dump())
        db.add(new_room)
        db.commit()
        db.refresh(new_room)
        return new_room
