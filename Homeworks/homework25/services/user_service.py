from sqlalchemy.ext.asyncio import AsyncSession
from repositories import UserRepository
from fastapi import HTTPException, status
from schemas import UserCreate
from core import hash_password


class UserService:
    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def get_all_users(self):
        return await self.repository.get_all_users()

    async def get_user_by_id(self, id: int):
        user = await self.repository.get_user_by_id(id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="No user found"
            )
        return user

    async def create_user(self, data: UserCreate):
        user = await self.repository.get_user_by_email(data.email)
        if user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Email already registered"
            )
        hashed = hash_password(data.password)

        return await self.repository.create_user(data.email, hashed)

    async def delete_user_by_id(self, id: int):
        user = await self.repository.get_user_by_id(id)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        await self.repository.delete_user_by_id(id)

        return user
