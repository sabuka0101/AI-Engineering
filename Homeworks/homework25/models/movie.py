from core.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String


class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    movie_name: Mapped[str] = mapped_column(String(50))
    release_year: Mapped[int] = mapped_column(nullable=True)
    duration_minutes: Mapped[int]
    is_deleted: Mapped[bool] = mapped_column(default=False)
