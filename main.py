from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Addition API", version="1.0")

# Request body schema
class Numbers(BaseModel):
    num1: int
    num2: int

@app.get("/")
def health_check():
    return {"status": "API is running"}

@app.post("/add")
def add_numbers(data: Numbers):
    result = data.num1 + data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "sum": result
    }
