from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.books import Book
from schemas.books import SBookAdd


class BookRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_one(self, book_data: SBookAdd) -> Book:
        book = Book(**book_data.model_dump())

        self.session.add(book)
        await self.session.commit()
        await self.session.refresh(book)

        return book

    async def find_all(self) -> list[Book]:
        query = select(Book)
        result = await self.session.execute(query)

        return list(result.scalars().all())

    async def find_by_id(self, book_id: int) -> Book | None:
        query = select(Book).where(Book.id == book_id)
        result = await self.session.execute(query)

        return result.scalar_one_or_none()

    async def update(
        self,
        book_id: int,
        book_data: SBookAdd
    ) -> Book | None:

        book = await self.find_by_id(book_id)

        if book is None:
            return None

        for key, value in book_data.model_dump().items():
            setattr(book, key, value)

        await self.session.commit()
        await self.session.refresh(book)

        return book

    async def delete(self, book_id: int) -> bool:
        book = await self.find_by_id(book_id)

        if book is None:
            return False

        await self.session.delete(book)
        await self.session.commit()

        return True
