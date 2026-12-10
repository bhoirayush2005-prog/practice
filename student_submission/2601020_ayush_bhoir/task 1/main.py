from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Homepage
@app.get("/")
def home():
    return {
        "message": "Welcome to Calculator API"
    }


# Health check
@app.get("/health")
def health():
    return {
        "message": "Server is running"
    }


# Pydantic model
class CalculatorInput(BaseModel):
    num1: float
    num2: float


# Addition
@app.post("/addition")
def addition(data: CalculatorInput):
    return {
        "result": data.num1 + data.num2
    }


# Subtraction
@app.post("/subtraction")
def subtraction(data: CalculatorInput):
    return {
        "result": data.num1 - data.num2
    }


# Multiplication
@app.post("/multiply")
def multiply(data: CalculatorInput):
    return {
        "result": data.num1 * data.num2
    }


# Division
@app.post("/division")
def division(data: CalculatorInput):

    if data.num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero not allowed"
        )

    return {
        "result": data.num1 / data.num2
    }
