



from sqladmin import ModelView

from app.users.models import Users
from app.bookings.models import Bookings

class UsersAdmin(ModelView, model=Users):
    column_list = [Users.id, Users.email] # type: ignore
    can_delete = False
    name = "Пользователь"
    name_plural = "Пользователи"
    icon = "fa-solid fa-user"
    column_details_exclude_list = [Users.hashed_password] # type: ignore

class BookingsAdmin(ModelView, model=Bookings):
    column_list = [c.name for c in Bookings.__table__.c] + [Bookings.user] # type: ignore
    name = "Бронь"
    name_plural = "Брони"

    column_details_exclude_list = [Users.hashed_password] # type: ignore
