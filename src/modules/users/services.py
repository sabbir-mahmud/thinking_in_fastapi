from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.modules.users.models import User


class UserService:
    def get_user(self, email: str, session: AsyncSession) -> User | None:
        statement = select(User).where(User.email == email)
        result = session.exec(statement)
        user = result.first()
        return user
