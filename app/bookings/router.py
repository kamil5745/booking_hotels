from datetime import date
from fastapi import APIRouter, Depends, Request, status
from pydantic import parse_obj_as
from fastapi import BackgroundTasks
from fastapi_versioning import version

from app.bookings.dao import BookingDAO
from app.bookings.schemas import SBooking, SBookingResponse
from app.exceptions import BookingNotFoundException, RoomConnotBeBooked
from app.tasks.tasks import send_booking_confirmation_email
from app.users.dependencies import get_current_user
from app.users.models import Users

router = APIRouter(
    prefix='/bookings',
    tags=['Бронирование']
)

@router.get('', response_model= list[SBookingResponse])
@version(1)
async def get_bookings(user: Users = Depends(get_current_user)):
    return await BookingDAO.find_all(user_id=user.id) # type: ignore


@router.post('', response_model=SBooking)
@version(2)
async def add_booking(
    background_tasks: BackgroundTasks,
    room_id: int, 
    date_from: date,
    date_to: date,
    user: Users = Depends(get_current_user),
):
    booking = await BookingDAO.add(user.id, room_id, date_from, date_to)
    if not booking:
        raise RoomConnotBeBooked()
    booking_dict = parse_obj_as(SBooking, booking).dict()
    # вариант с celery
    # send_booking_confirmation_email.delay(booking_dict, user.email)
    # вариант встроенный background tasks
    background_tasks.add_task(send_booking_confirmation_email, booking_dict, user.email) # type: ignore
    return booking_dict


@router.delete('/{booking_id}', status_code=status.HTTP_204_NO_CONTENT) 
@version(1)
async def delete_booking(
    booking_id: int,
    user: Users = Depends(get_current_user)
):
    deleted_booking = await BookingDAO.delete_user_booking(booking_id, user.id) # type: ignore
    if not deleted_booking:
        raise BookingNotFoundException()


@router.get('/{booking_id}')
@version(1)
def get_booking(booking_id: int):
    pass