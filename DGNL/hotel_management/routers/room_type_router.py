


from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from services.room_type_service import RoomTypeService

router = APIRouter(
    prefix="/roomtypes",
    tags=["Roomtypes"]
)

@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_room_type(
    id: int, 
    db: Session = Depends(get_db)
):
    return RoomTypeService.delete_room_type(db=db, room_type_id=id)


