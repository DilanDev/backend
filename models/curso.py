from pydantic import BaseModel
from typing import Optional, List

class Evaluacion(BaseModel):   # Documento embebido
    nombre: str                # "Parcial 1", "Final"
    porcentaje: float          # 30.0, 40.0

class Curso(BaseModel):
    nombre: str
    creditos: int
    docente: str
    semestre: str              # "2026-1"
    evaluaciones: List[Evaluacion] = []

class CursoUpdate(BaseModel):
    nombre: Optional[str] = None
    creditos: Optional[int] = None
    docente: Optional[str] = None