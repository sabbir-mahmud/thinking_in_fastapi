from fastapi import APIRouter, Depends, HTTPException, status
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
    if user:
        return {
            "status_code": status.HTTP_201_CREATED,
            "message": "Registration successfully!",
        }

    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Failed to register!",
    )
