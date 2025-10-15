from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
  title: str
  author: str
  published_year: Optional[int] = None
  isbn : Optional[int] = None
  description: Optional[int] = None


