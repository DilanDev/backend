from fastapi import APIRouter
from database.connection import matriculas_col

router = APIRouter(prefix="/reportes", tags=["Reportes"])

# Consulta 1 — Promedio de notas por carrera
@router.get("/promedio-por-carrera")
async def promedio_por_carrera():
    pipeline = [
        {"$lookup": {
            "from": "estudiantes",
            "localField": "id_estudiante",
            "foreignField": "_id",
            "as": "estudiante"
        }},
        {"$unwind": {
            "path": "$estudiante",
            "preserveNullAndEmptyArrays": False
        }},
        {"$group": {
            "_id": "$estudiante.carrera",
            "promedio": {"$avg": "$nota_final"},
            "total_estudiantes": {"$sum": 1}
        }},
        {"$sort": {"promedio": -1}},
        {"$project": {
            "carrera": "$_id",
            "promedio": {"$round": ["$promedio", 2]},
            "total_estudiantes": 1,
            "_id": 0
        }}
    ]
    try:
        result = await matriculas_col.aggregate(pipeline).to_list(None)
        return result
    except Exception as e:
        return {"error": str(e)}

# Consulta 2 — Top 5 estudiantes con mejor promedio
@router.get("/top-estudiantes")
async def top_estudiantes():
    pipeline = [
        {"$match": {"nota_final": {"$gte": 3.0}}},
        {"$group": {
            "_id": "$id_estudiante",
            "promedio": {"$avg": "$nota_final"},
            "cursos_aprobados": {"$sum": 1}
        }},
        {"$sort": {"promedio": -1}},
        {"$limit": 5},
        {"$lookup": {
            "from": "estudiantes",
            "localField": "_id",
            "foreignField": "_id",
            "as": "estudiante"
        }},
        {"$unwind": {
            "path": "$estudiante",
            "preserveNullAndEmptyArrays": False
        }},
        {"$project": {
            "nombre": "$estudiante.nombre",
            "carrera": "$estudiante.carrera",
            "promedio": {"$round": ["$promedio", 2]},
            "cursos_aprobados": 1,
            "_id": 0
        }}
    ]
    try:
        result = await matriculas_col.aggregate(pipeline).to_list(None)
        return result
    except Exception as e:
        return {"error": str(e)}

# Consulta 3 — Cursos con más estudiantes en riesgo
@router.get("/cursos-en-riesgo")
async def cursos_en_riesgo():
    pipeline = [
        {"$match": {"nota_final": {"$lt": 3.0}}},
        {"$group": {
            "_id": {"curso": "$id_curso", "semestre": "$semestre"},
            "estudiantes_en_riesgo": {"$sum": 1}
        }},
        {"$sort": {"estudiantes_en_riesgo": -1}},
        {"$lookup": {
            "from": "cursos",
            "localField": "_id.curso",
            "foreignField": "_id",
            "as": "curso"
        }},
        {"$unwind": {
            "path": "$curso",
            "preserveNullAndEmptyArrays": False
        }},
        {"$project": {
            "curso": "$curso.nombre",
            "semestre": "$_id.semestre",
            "estudiantes_en_riesgo": 1,
            "_id": 0
        }}
    ]
    try:
        result = await matriculas_col.aggregate(pipeline).to_list(None)
        return result
    except Exception as e:
        return {"error": str(e)}