from .models import SensorData
from .ml_engine import predict_fire_risk
from .rover_control import deploy_rover
from fastapi import FastAPI


app = FastAPI(title="F.R.A.N.K System HUB")

@app.get("/")
def root():
    return {"status": "System HUB online 🔥"}

@app.post("/sensor-data")
def receive_sensor_data(data: SensorData):
    risk = predict_fire_risk(data)

    if risk["level"] == "CRITICAL":
        deploy_rover(data.latitude, data.longitude)

    return {
        "risk_level": risk["level"],
        "risk_score": risk["score"]
    }
