from typing import Optional

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.modules.users.models import User
from src.modules.users.schemas import UserCreateModel
from src.modules.users.utils import generate_passwd_hash


class UserService:
    async def get_user(self, email: str, session: AsyncSession) -> Optional[User]:
        if not email:
            return None

        email = email.strip().lower()
        statement = select(User).where(User.email == email)
        result = await session.execute(statement)
        return result.first()

    async def is_exists(self, email: str, session: AsyncSession) -> bool:
        user = await self.get_user(email, session)
        return user is not None

    async def create_user(self, _data: UserCreateModel, session: AsyncSession) -> User:
        user_data = _data.model_dump(exclude_unset=True)
        email = user_data.get("email", "").strip().lower()

        if await self.is_exists(email, session):
            raise ValueError(f"User with email '{email}' already exists.")

        password = user_data.pop("password", None)
        if not password:
            raise ValueError("Password is required.")

        hashed_password = generate_passwd_hash(password)

        user = User(
            **user_data,
            password_hash=hashed_password,
            role="user",
        )

        session.add(user)
        try:
            await session.commit()
            await session.refresh(user)
        except Exception:
            await session.rollback()
            raise

        return user
