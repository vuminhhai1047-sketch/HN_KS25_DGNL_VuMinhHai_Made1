

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.room_types import RoomtypeModels
from models.room import RoomsModels

class RoomTypeService:
    @staticmethod
    def delete_room_type(db: Session, room_type_id: int) -> dict:
        room_type = db.query(RoomtypeModels).filter(RoomtypeModels.id == room_type_id).first()
        if not room_type:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Loại phòng có ID {room_type_id} không tồn tại."
            )
        room_count = db.query(RoomsModels).filter(RoomsModels.room_type_id == room_type_id).count()
        if room_count > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Không thể xóa loại phòng này vì đang chứa {room_count} phòng."
            )

        db.delete(room_type)
        db.commit()
        return {"message": f"Đã xóa thành công loại phòng ID {room_type_id}"}




