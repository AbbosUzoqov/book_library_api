from motor.motor_asyncio import AsyncIOMotorClient
import os
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URL)
database = client.book_library
books_collection = database.get_collection("books")
