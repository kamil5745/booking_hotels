from app.dao.base import BaseDAO
from app.users.models import Users


class RoomDAO(BaseDAO):
    model = Users