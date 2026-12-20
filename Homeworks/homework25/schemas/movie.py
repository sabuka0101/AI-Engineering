from pydantic import BaseModel, Field


class MovieCreate(BaseModel):
    movie_name: str = Field(min_length=1, max_length=50)
    release_year: int | None = None
    duration_minutes: int = Field(gt=0)


class MovieUpdate(BaseModel):
    movie_name: str | None = Field(default=None, min_length=1, max_length=50)
    release_year: int | None = None
    duration_minutes: int | None = Field(default=None, gt=0)


class MovieResponse(BaseModel):
    id: int
    movie_name: str
    release_year: int | None
    duration_minutes: int
