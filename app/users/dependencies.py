from datetime import datetime
from fastapi import Depends, Request
from jose import jwt, JWSError

from app.config import settings
from app.exceptions import IncorrectTokenFormatException, TokenAbsentException, TokenExpiredException, UserIsNotPresentException
from app.users.dao import UsersDAO

def get_token(request: Request) -> str:
    token = request.cookies.get('booking_access_token')
    if not token:
        raise TokenAbsentException
    return token

async def get_current_user(token: str=Depends(get_token)):
    try:
        payload = jwt.decode(
            token, settings.AUTH_SECRET_KEY, settings.AUTH_ALGORITHM
    )
    except JWSError:
        raise IncorrectTokenFormatException
    
    expire: int | str | None = payload.get('exp')
    if (not expire) or (int(expire) < datetime.utcnow().timestamp()):
        raise TokenExpiredException
    
    user_id: str | None = payload.get('sub')
    if not user_id: 
        raise UserIsNotPresentException
    
    user = await UsersDAO.find_by_id(int(user_id)) # type: ignore
    if not user:
        raise UserIsNotPresentException
    
    return user
