from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from main import run_full_analysis
from data.cleaned.cleaned_data import clean_leads, clean_deals, clean_usage
from engine.simulation import simulate_scenario

app = FastAPI(title="ICP Alignment System API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SimulationRequest(BaseModel):
    scenario: dict

from fastapi import HTTPException

@app.get("/analyze")
def analyze():
    try:
        result = run_full_analysis()
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/simulate")
def simulate(request: SimulationRequest):
    data = {"leads": clean_leads(), "deals": clean_deals(), "usage": clean_usage()}
    return simulate_scenario(request.scenario, data)

@app.get("/health")
def health():
    return {"status": "ok"}