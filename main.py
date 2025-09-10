from typing import List, Optional
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Cursos(BaseModel):
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    level: str
    hours: int

cursos_db = []

@app.get("/cursos/", response_model=List[Cursos])
def get_cursos():
    return cursos_db

@app.post("/cursos/", response_model=Cursos)
def create_curso(curso: Cursos):
    curso.id = str(uuid.uuid4())
    cursos_db.append(curso)
    return curso

@app.get("/cursos/{curso_id}", response_model=Cursos)
def get_curso(curso_id: str):
    curso=next((c for c in cursos_db if c.id == curso_id), None)
    if curso is None:
        raise HTTPException(status_code=404, detail="not found")
    return curso

@app.put("/cursos/{curso_id}", response_model=Cursos)
def update_curso(curso_id: str, updated_curso: Cursos):
    curso=next((c for c in cursos_db if c.id == curso_id), None)
    if curso is None:
        raise HTTPException(status_code=404, detail="not found")
    update_curso.id = curso_id
    index=cursos_db.index(curso)
    cursos_db[index] = updated_curso
    return updated_curso

@app.delete("/cursos/{curso_id}", response_model=Cursos)
def delete_curso(curso_id: str):
    curso=next((c for c in cursos_db if c.id == curso_id), None)
    if curso is None:
        raise HTTPException(status_code=404, detail="not found")
    cursos_db.remove(curso)
    return curso