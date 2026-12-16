from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String
from pydantic import BaseModel, Field


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30))
    author: Mapped[str] = mapped_column(String(50))
    pages: Mapped[int | None]
    is_available: Mapped[bool] = mapped_column(default=False)


class BookCreateResponse(BaseModel):
    id: int
    title: str
    author: str
    pages: int | None
    is_available: bool = Field(default=False)
