import requests

def fetch_book_details(isbn: str):
  url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
  response = requests.get(url)
  data = response.json()
  if "items" in data:
    info = data["items"][0]["volumeInfo"]
    return {
      "title":info.get("title"),
      "author": ", ".join(info.get("authors",[])),
      "description": info.get("description"),
      "published_year": info.get("publishedDate","")[:4]
    }

  return None