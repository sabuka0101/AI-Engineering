from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import User


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_users(self):
        select_all = select(User).where(User.is_active == True)
        result = await self.db.scalars(select_all)
        return result.all()

    async def get_user_by_id(self, id: int):
        select_user = select(User).where(User.id == id, User.is_active == True)
        result = await self.db.scalars(select_user)
        user = result.first()

        return user

    async def get_user_by_email(self, email: str):
        select_user = select(User).where(User.email == email)
        result = await self.db.scalars(select_user)
        user = result.first()

        return user

    async def create_user(self, email: str, hashed_password: str):
        user = User(email=email, hash_password=hashed_password)
        self.db.add(user)
        await self.db.commit()

        return user

    async def delete_user_by_id(self, id: int):
        select_user = select(User).where(User.id == id)
        result = await self.db.scalars(select_user)
        user = result.first()

        user.is_active = False

        await self.db.commit()
        return user
