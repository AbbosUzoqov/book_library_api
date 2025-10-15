from fastapi import APIRouter, HTTPException
from app.models.book_models import Book
from app.db.mongo_client import books_collection
from bson import ObjectId

router = APIRouter(prefix="/books", tags=['Books'])

@router.get("/")
async def  get_books():
  books = await books_collection.find().to_list(100)
  return books


@router.post("/")
async def add_book(book:Book):
  new_book = await books_collection.insert_one(book.dict())
  return {'id':str(new_book.inserted_id)}

@router.put("/{book_id}")
async def update_book(book_id: str, book: Book):
  result = await books_collection.update_one(
    {"_id": ObjectId(book_id)}, {"$set":book.dict()}
  )
  if result.modified_count == 0:
    raise HTTPException(404, "Book not found")
  return {'msg': "Book updated"}

@router.delete("/{book_id}")
async def delete_book(book_id: str):
  result = await books_collection.delete_one({"_id": ObjectId(book_id)})
  if result.deleted_count == 0:
    raise HTTPException(404, "Book not found")
  return {"msg": "Book deleted"}

