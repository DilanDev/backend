from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database.connection import cursos_col
from models.curso import Curso, CursoUpdate

router = APIRouter(prefix="/cursos", tags=["Cursos"])

def parse(doc) -> dict:
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@router.get("/")
async def listar():
    result = []
    async for doc in cursos_col.find():
        result.append(parse(doc))
    return result

@router.get("/{id}")
async def obtener(id: str):
    doc = await cursos_col.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(404, "Curso no encontrado")
    return parse(doc)

@router.post("/", status_code=201)
async def crear(curso: Curso):
    result = await cursos_col.insert_one(curso.dict())
    return {"id": str(result.inserted_id)}

@router.put("/{id}")
async def actualizar(id: str, datos: CursoUpdate):
    update = {k: v for k, v in datos.dict().items() if v is not None}
    await cursos_col.update_one({"_id": ObjectId(id)}, {"$set": update})
    return {"mensaje": "Actualizado"}

@router.delete("/{id}")
async def eliminar(id: str):
    await cursos_col.delete_one({"_id": ObjectId(id)})
    return {"mensaje": "Eliminado"}