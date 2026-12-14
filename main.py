from fastapi import FastAPI
import db_book_store as db
import log
from pydantic import BaseModel,Field



app = FastAPI()


class Book(BaseModel):
    title: str = Field(max_length=100)
    author: str = Field(max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(gt=0)
    category: str = Field(max_length=100)




db.start_db()
@app.get("/books")
def get_all_books(category=None):
    books = db.drawn_books(category)
    for book in books:
        print(book)
    return books


@app.get("/books/{book_id}")
def draw_book_by_id(book_id):
    book = db.drow_book_by_id(book_id)
    return book


@app.post("/books")
def add_new_book(book:Book):
    masage = db.add_book(book)
    return masage


@app.put("/books/{book_id}")
def update_book(book_id:int,book:Book):
    book = db.update_book_by_id(book_id,book)
    print(book)
    return book


@app.delete("/books/{book_id}")
def delete_book(book_id):
    masage = db.delete_book_by_id(book_id)
    return masage


@app.get("/books/{book_id}/sale-price")
def show_price(book_id:int,discount_percent:int):
    print(type(book_id),type(discount_percent))
    price = log.s(book_id,discount_percent)
    return price

