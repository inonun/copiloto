from fastapi import HTTPException
from copiloto.main import app


def test_health_responde_ok():
    raise HTTPException(status_code=500, detail="sabotaje controlado")