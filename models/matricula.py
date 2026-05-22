from pydantic import BaseModel
from typing import Optional

class Matricula(BaseModel):
    id_estudiante: str   # ObjectId como string
    id_curso: str        # ObjectId como string
    semestre: str
    nota_parcial: Optional[float] = None
    nota_final: Optional[float] = None

class MatriculaUpdate(BaseModel):
    nota_parcial: Optional[float] = None
    nota_final: Optional[float] = None