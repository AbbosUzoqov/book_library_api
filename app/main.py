from fastapi import FastAPI
from app.routes import book_routes

app = FastAPI(title="Book Library API")

app.include_router(book_routes.router)

@app.get("/")
def home():
  return {"message":"Welcome to Book Library API"}
  