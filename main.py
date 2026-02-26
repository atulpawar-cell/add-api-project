from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
import os
import secrets

app = FastAPI(title="Addition API with Basic Auth")

# ---- BASIC AUTH CONFIG ----
security = HTTPBasic()

BASIC_AUTH_USERNAME = os.getenv("BASIC_AUTH_USERNAME", "admin")
BASIC_AUTH_PASSWORD = os.getenv("BASIC_AUTH_PASSWORD", "password")

def validate_basic_auth(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = secrets.compare_digest(
        credentials.username, BASIC_AUTH_USERNAME
    )
    correct_password = secrets.compare_digest(
        credentials.password, BASIC_AUTH_PASSWORD
    )

    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.username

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
    username: str = Depends(validate_basic_auth)
):
    return {
        "num1": data.num1,
        "num2": data.num2,
        "sum": data.num1 + data.num2
    }