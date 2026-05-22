from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database.connection import estudiantes_col
from models.estudiante import Estudiante, EstudianteUpdate

router = APIRouter(prefix="/estudiantes", tags=["Estudiantes"])

def parse(doc) -> dict:
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@router.get("/")
async def listar():
    result = []
    async for doc in estudiantes_col.find():
        result.append(parse(doc))
    return result

@router.get("/{id}")
async def obtener(id: str):
    doc = await estudiantes_col.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(404, "Estudiante no encontrado")
    return parse(doc)

@router.post("/", status_code=201)
async def crear(estudiante: Estudiante):
    result = await estudiantes_col.insert_one(estudiante.dict())
    return {"id": str(result.inserted_id)}

@router.put("/{id}")
async def actualizar(id: str, datos: EstudianteUpdate):
    update = {k: v for k, v in datos.dict().items() if v is not None}
    await estudiantes_col.update_one({"_id": ObjectId(id)}, {"$set": update})
    return {"mensaje": "Actualizado"}

@router.delete("/{id}")
async def eliminar(id: str):
    await estudiantes_col.delete_one({"_id": ObjectId(id)})
    return {"mensaje": "Eliminado"}