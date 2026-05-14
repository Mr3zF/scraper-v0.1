from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BMIInput(BaseModel):
    weight: float
    height: float

@app.post("/bmi")
def calculate_bmi(data: BMIInput):
    bmi = data.weight / (data.height ** 2)
