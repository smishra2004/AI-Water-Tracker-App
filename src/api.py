from fastapi import FastAPI    
from pydantic import BaseModel
import database    
from database import log_intake
from database import get_history_intake
from agent import water_intake
from logger import log_messages

agent = water_intake()

app = FastAPI()


class waterIntakeRequest(BaseModel):
    user_id : str
    intake_ml : int

@app.post("/log-intake")
async def log_water_intake(request:waterIntakeRequest):
    log_intake(request.user_id,request.intake_ml)
    analysis = agent.analyze(request.intake_ml)
    log_messages(f"user{request.user_id}logged{request.intake_ml}ml successfully")
    return {"message":"Water intake logged successfully","analysis":analysis}

@app.get("/history/{user_id}")
async def get_water_history(user_id:str):
    history = get_history_intake(user_id)
    return {"user_id":user_id,"history":history}
    