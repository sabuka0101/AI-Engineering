from sqlalchemy.ext.asyncio import AsyncSession
from repositories import MovieRepository
from fastapi import HTTPException, status


class MovieService:
    def __init__(self, db: AsyncSession):
        self.repository = MovieRepository(db)

    async def get_movie_by_id(self, id: int):
        movie = await self.repository.get_movie_by_id(id)
        if not movie:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="No movie found"
            )
        return movie

    async def update_movie_by_id(
        self,
        id: int,
        movie_name: str | None,
        release_year: int | None,
        duration_minutes: int | None,
    ):

        movie = await self.repository.get_movie_by_id(id)
        if movie is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found"
            )

        return await self.repository.update_movie_by_id(
            id, movie_name, release_year, duration_minutes
        )

    async def delete_movie_by_id(self, id: int):
        movie = await self.repository.get_movie_by_id(id)

        if movie is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found"
            )
        await self.repository.delete_movie_by_id(id)

        return movie
