from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from schemas import MovieCreate, MovieUpdate, MovieResponse
from repositories import MovieRepository
from services import MovieService

router = APIRouter(prefix="/movies")


@router.get("/", response_model=list[MovieResponse])
async def get_movies(db: AsyncSession = Depends(get_db)):
    movie_repo = MovieRepository(db)
    movies = await movie_repo.get_all_movies()

    return movies


@router.get("/{id}", response_model=MovieResponse)
async def get_movie_by_id(id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    movie = await movie_serv.get_movie_by_id(id)

    return movie


@router.post("/", response_model=MovieResponse, status_code=201)
async def create_movie(movie: MovieCreate, db: AsyncSession = Depends(get_db)):
    movie_repo = MovieRepository(db)
    movie = await movie_repo.create_movie(
        movie.movie_name,
        movie.duration_minutes,
        movie.release_year,
    )

    return movie


@router.patch("/{id}", response_model=MovieResponse)
async def update_movie(id: int, movie: MovieUpdate, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    movie = await movie_serv.update_movie_by_id(
        id, movie.movie_name, movie.release_year, movie.duration_minutes
    )

    return movie


@router.delete("/{id}", response_model=MovieResponse)
async def delete_movie(id: int, db: AsyncSession = Depends(get_db)):
    movie_serv = MovieService(db)
    movie = await movie_serv.delete_movie_by_id(id)

    return movie
