"""Conecta la página web con el detector."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from detector import analizar_mensaje

app = FastAPI(title="¿Es estafa?")


class Consulta(BaseModel):
    mensaje: str = Field(min_length=1, max_length=2000)


@app.post("/api/analizar")
def analizar(consulta: Consulta):
    """Recibe un mensaje y devuelve el análisis. No guarda nada."""
    return analizar_mensaje(consulta.mensaje)
