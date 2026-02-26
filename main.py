from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security.api_key import APIKeyHeader
from pydantic import BaseModel
import os

app = FastAPI(title="Addition API with API Key Auth")

# ---- API KEY CONFIG ----
API_KEY_NAME = "X-API-KEY"
API_KEY = os.getenv("API_KEY", "my-secret-key")  # store in env in real usage

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

def validate_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    return api_key

# ---- REQUEST MODEL ----
class Numbers(BaseModel):
    num1: int
    num2: int

# ---- ENDPOINTS ----
@app.get("/")
def health_check():
    return {"status": "API is running"}

@app.post("/add")
def add_numbers(
    data: Numbers,
    api_key: str = Depends(validate_api_key)
):
    return {
        "num1": data.num1,
        "num2": data.num2,
        "sum": data.num1 + data.num2
    }