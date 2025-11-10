from fastapi import APIRouter, BackgroundTasks, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession

from src.db.main import get_session
from src.modules.users.schemas import UserCreateModel
from src.modules.users.services import UserService

auth_router = APIRouter()
user_service = UserService()


@auth_router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model_exclude_none=True,
)
async def register_user(
    _data: UserCreateModel,
    session: AsyncSession = Depends(get_session),
):
    user = await user_service.create_user(_data, session)
    return user
