from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str | None = None


books_db = {}


@app.post("/books")
async def create_book(book: Book):
    book_id = len(books_db) + 1
    books_db[book_id] = book

    return {
        "book_id": book_id,
        "book": book
    }


@app.get("/books")
async def get_books():
    return books_db


@app.get("/book/{book_id}")
async def get_book(book_id: int):
    if book_id not in books_db:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )
    
    return books_db[book_id]


@app.put("/books/{book_id}")
async def update_book(book_id: int, book: Book):
    if book_id not in books_db:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    books_db[book_id] = book

    return {
        "book_id": book_id,
        "book": book
    }


@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    if book_id not in books_db:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )
    del books_db[book_id]

    return {
        "message": "Book deleted successfully"
    }


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
