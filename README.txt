# Addition API (FastAPI)

Simple API that accepts two numbers and returns their sum.

## API Endpoints

### Health Check
GET /

### Add Numbers
POST /add

#### Request Body
{
  "num1": 10,
  "num2": 20
}

#### Response
{
  "num1": 10,
  "num2": 20,
  "sum": 30
}

## Run Locally

pip install -r requirements.txt
uvicorn main:app --reload

Swagger UI:
http://127.0.0.1:8000/docs