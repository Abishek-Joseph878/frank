from pydantic import BaseModel

class SensorData(BaseModel):
    temperature: float
    humidity: float
    gas: float
    wind_speed: float
    latitude: float
    longitude: float
