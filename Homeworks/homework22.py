from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
import os
from dotenv import load_dotenv

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL"))


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    published_year: Mapped[int]
    is_available: Mapped[bool] = mapped_column(default=True)


Base.metadata.create_all(engine)


def add_book(title, author, published_year, is_available=True):
    with Session(engine) as session:
        book = Book(
            title=title,
            author=author,
            published_year=published_year,
            is_available=is_available,
        )
        session.add(book)
        session.commit()
        print(f"Added: {title}")


# add_book("1984", "George Orwell", 1949)
# add_book("Harry Potter", "J.K. Rowling", 1997)
# add_book("The Hobbit", "J.R.R. Tolkien", 1937, False)
# add_book("The Little Prince", "Antoine de Saint-Exupery", 1943)
# add_book("Crime and Punishment", "Fyodor Dostoevsky", 1866, False)
# add_book("Dune", "Frank Herbert", 1965, False)


def get_all_books():
    with Session(engine) as session:
        stmt = select(Book)
        return session.scalars(stmt).all()


def get_available_books():
    with Session(engine) as session:
        stmt = select(Book).where(Book.is_available == True)
        return session.scalars(stmt).all()


def find_books_by_author(author):
    with Session(engine) as session:
        stmt = select(Book).where(Book.author.ilike(f"%{author}%"))
        return session.scalars(stmt).all()


for book in get_all_books():
    print(
        f"Title:{book.title} Author:{book.author} Year:{book.published_year} Available:{book.is_available}"
    )

for book in get_available_books():
    print(book.title)

for book in find_books_by_author("George Orwell"):
    print(book.title)


def update_books_byId(book_id, is_available):
    with Session(engine) as session:
        book = session.scalars(select(Book).where(Book.id == book_id)).first()

        if book is None:
            print(f"Book with id {book_id} not found")
            return

        book.is_available = is_available
        session.commit()
        print(f"Updated {book.title}")


update_books_byId(1, False)


def delete_book_byId(book_id):

    with Session(engine) as session:
        book = session.scalars(select(Book).where(Book.id == book_id)).first()

        if book is None:
            print(f"Book with id {book_id} not found")
            return
        session.delete(book)
        session.commit()
        print(f"Deleted {book.title}")


delete_book_byId(3)
