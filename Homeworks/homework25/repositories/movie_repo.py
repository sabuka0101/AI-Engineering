from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Movie


class MovieRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_movies(self):
        select_all = select(Movie).where(Movie.is_deleted == False)
        result = await self.db.scalars(select_all)
        return result.all()

    async def get_movie_by_id(self, id: int):
        select_movie = select(Movie).where(Movie.id == id, Movie.is_deleted == False)
        result = await self.db.scalars(select_movie)
        movie = result.first()

        return movie

    async def create_movie(
        self, movie_name: str, duration_minutes: int, release_year: int | None = None
    ):
        movie = Movie(
            movie_name=movie_name,
            release_year=release_year,
            duration_minutes=duration_minutes,
        )
        self.db.add(movie)
        await self.db.commit()

        return movie

    async def update_movie_by_id(
        self,
        id: int,
        movie_name: str | None,
        release_year: int | None,
        duration_minutes: int | None,
    ):
        select_movie = select(Movie).where(Movie.id == id)
        result = await self.db.scalars(select_movie)
        movie = result.first()
        if movie_name is not None:
            movie.movie_name = movie_name
        if release_year is not None:
            movie.release_year = release_year
        if duration_minutes is not None:
            movie.duration_minutes = duration_minutes

        await self.db.commit()
        return movie

    async def delete_movie_by_id(self, id: int):
        select_movie = select(Movie).where(Movie.id == id)
        result = await self.db.scalars(select_movie)
        movie = result.first()

        movie.is_deleted = True

        await self.db.commit()
        return movie
