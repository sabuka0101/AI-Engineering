from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core import get_db
from schemas import UserCreate, UserResponse
from services import UserService

router = APIRouter(prefix="/users")


@router.get("/", response_model=list[UserResponse])
async def get_users(db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    users = await user_serv.get_all_users()

    return users


@router.get("/{id}", response_model=UserResponse)
async def get_user_by_id(id: int, db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    user = await user_serv.get_user_by_id(id)

    return user


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    user = await user_serv.create_user(user)

    return user


@router.delete("/{id}", response_model=UserResponse)
async def delete_user(id: int, db: AsyncSession = Depends(get_db)):
    user_serv = UserService(db)
    user = await user_serv.delete_user_by_id(id)

    return user
