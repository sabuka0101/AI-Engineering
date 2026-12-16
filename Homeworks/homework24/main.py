from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from fastapi import Depends, FastAPI, HTTPException
import os
from dotenv import load_dotenv
from models import Book, BookCreateResponse, Base

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))

SessionLocal = sessionmaker(bind=engine)

app = FastAPI()

Base.metadata.create_all(engine)

with SessionLocal() as session:
    if session.scalar(select(Book)) is None:
        session.add_all(
            [
                Book(
                    title="1984", author="George Orwell", pages=328, is_available=True
                ),
                Book(title="Dune", author="Frank Herbert", pages=412),
                Book(title="The Hobbit", author="J.R.R. Tolkien"),
            ]
        )
        session.commit()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_book_or_404(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalars(stmt).first()

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


@app.get("/books", response_model=list[BookCreateResponse])
def get_books(available: bool | None = None, db: Session = Depends(get_db)):
    stmt = select(Book)
    if available is not None:
        stmt = stmt.where(Book.is_available == available)
    books = db.scalars(stmt).all()
    return books


@app.get("/books/{book_id}", response_model=BookCreateResponse)
def get_book(book: Book = Depends(get_book_or_404)):
    return book
