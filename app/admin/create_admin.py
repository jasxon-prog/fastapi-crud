import asyncio
from app.models.user import User
from app.auth.token import get_password_hash
from app.core.database import AsyncSessionLocal  # <-- shu joyni to'g'ri import qilish kerak
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def create_default_admin(session: AsyncSession):
    result = await session.execute(select(User).where(User.username == "a"))
    existing_user = result.scalars().first()

    if not existing_user:
        hashed_password = get_password_hash("1")
        user = User(
            username="a",
            hashed_password=hashed_password,
        )
        session.add(user)
        await session.commit()
        print("✅ Superadmin user 'a' yaratildi")
    else:
        print("ℹ️ Superadmin 'a' allaqachon mavjud")


async def main():
    async with AsyncSessionLocal() as session:
        await create_default_admin(session)


if __name__ == "__main__":
    asyncio.run(main())


