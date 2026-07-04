from fastapi import FastAPI
from pydantic import BaseModel
from src.model import ChladniEmbedding
app = FastAPI()
chladni = ChladniEmbedding()
class CoordinateData(BaseModel):
    x: float
    y: float
    n: int
    m: int
@app.post("/pattern")
def pattern(data: CoordinateData):
    return {"amplitude": chladni.get_pattern(data.x, data.y, data.n, data.m)}