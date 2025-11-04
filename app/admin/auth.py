import email

from fastapi import Request
from sqladmin.authentication import AuthenticationBackend
from sqlalchemy import select
from app.models.user import User
from app.core.database import AsyncSessionLocal
from app.auth.token import verify_password


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:
        form = await request.form()
        username, password = form["username"], form["password"]

        async with AsyncSessionLocal() as session:
            result = await session.execute(
                select(User).where(User.username == username)
            )
            user: User | None = result.scalar_one_or_none()

            if not user or not user.hashed_password:
                return False

            if not verify_password(password, user.hashed_password):
                return False

            request.session.update({"token": f"admin:{user.id}"})
            return True

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        token = request.session.get("token")
        return bool(token)


authentication_backend = AdminAuth(secret_key="supersecretkey")
