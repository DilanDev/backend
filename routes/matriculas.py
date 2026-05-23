from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database.connection import matriculas_col
from models.matricula import Matricula, MatriculaUpdate

router = APIRouter(prefix="/matriculas", tags=["Matrículas"])

def parse(doc) -> dict:
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    # Convertir ObjectId a string en los campos de referencia
    if "id_estudiante" in doc and isinstance(doc["id_estudiante"], ObjectId):
        doc["id_estudiante"] = str(doc["id_estudiante"])
    if "id_curso" in doc and isinstance(doc["id_curso"], ObjectId):
        doc["id_curso"] = str(doc["id_curso"])
    return doc

@router.get("/")
async def listar():
    result = []
    async for doc in matriculas_col.find():
        result.append(parse(doc))
    return result

@router.get("/{id}")
async def obtener(id: str):
    doc = await matriculas_col.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(404, "Matrícula no encontrada")
    return parse(doc)

@router.post("/", status_code=201)
async def crear(matricula: Matricula):
    datos = matricula.dict()
    # Convertir strings a ObjectId al guardar
    datos["id_estudiante"] = ObjectId(datos["id_estudiante"])
    datos["id_curso"] = ObjectId(datos["id_curso"])
    result = await matriculas_col.insert_one(datos)
    return {"id": str(result.inserted_id)}

@router.put("/{id}")
async def actualizar(id: str, datos: MatriculaUpdate):
    update = {k: v for k, v in datos.dict().items() if v is not None}
    await matriculas_col.update_one({"_id": ObjectId(id)}, {"$set": update})
    return {"mensaje": "Actualizado"}

@router.delete("/{id}")
async def eliminar(id: str):
    await matriculas_col.delete_one({"_id": ObjectId(id)})
    return {"mensaje": "Eliminado"}