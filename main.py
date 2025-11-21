from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Deportista(BaseModel):
    id: int
    nombre: str
    edad: int
    disciplina: str

# Lista para almacenar los deportistas (debe estar fuera de la clase)
deportistas = []

@app.get("/")
def read_root():
    return {"mensaje": "API de registro de deportistas en ejecución"}

@app.post("/deportistas/")
def agregar_deportista(dep: Deportista):
    deportistas.append(dep)
    return {"mensaje": "Deportista agregado", "total": len(deportistas)}

@app.get("/deportistas/")
def listar_deportistas():
    return deportistas
