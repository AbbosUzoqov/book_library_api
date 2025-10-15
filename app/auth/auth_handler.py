from fastapi import HTTPException, Header


API_KEY = "super_secret_key"

def verify_token(token: str = Header(...)):
  if token != API_KEY:
    raise HTTPException(401, "Unauthorized")

    