from fastapi import FastAPI
from pydantic import BaseModel
from triage import calculate_esi

app = FastAPI()

class PatientInput(BaseModel):
    name: str
    age: int
    symptoms: str
    temperature: float
    heart_rate: int
    respiratory_rate: int

@app.get("/")
def home():
    return {"message": "MediScan Gateway API Running"}

@app.post("/triage")
def triage_patient(data: PatientInput):
    esi_level = calculate_esi(data)
    
    return {
        "patient": data.name,
        "esi_level": esi_level,
        "priority": interpret_esi(esi_level)
    }

def interpret_esi(level):
    mapping = {
        1: "CRITICAL - Immediate",
        2: "High Priority",
        3: "Urgent",
        4: "Less Urgent",
        5: "Non-Urgent"
    }
    return mapping.get(level, "Unknown")