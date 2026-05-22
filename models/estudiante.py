from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class Estudiante(BaseModel):
    nombre: str
    codigo: str
    carrera: str
    email: str
    fecha_ingreso: str  # "YYYY-MM-DD"

class EstudianteUpdate(BaseModel):
    nombre: Optional[str] = None
    carrera: Optional[str] = None
    email: Optional[str] = None