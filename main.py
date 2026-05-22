from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import estudiantes, cursos, matriculas
from aggregations import reportes

app = FastAPI(title="Sistema Académico API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Puerto de Vite
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(estudiantes.router)
app.include_router(cursos.router)
app.include_router(matriculas.router)
app.include_router(reportes.router)