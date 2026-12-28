"""Conecta la página web con el detector."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from detector import analizar_mensaje

app = FastAPI(title="¿Es estafa?")
PAGINA = Path(__file__).parent / "index.html"


class Consulta(BaseModel):
    mensaje: str = Field(min_length=1, max_length=2000)


@app.get("/")
def inicio():
    """Muestra la página."""
    return FileResponse(PAGINA)


@app.post("/api/analizar")
def analizar(consulta: Consulta):
    """Recibe un mensaje y devuelve el análisis. No guarda nada."""
    return analizar_mensaje(consulta.mensaje)
