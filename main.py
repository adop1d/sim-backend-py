from typing import List, Optional
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Productos(BaseModel):
    id: Optional[str] = None
    name: str
    description: Optional[str] = None
    level: str
    hours: int

falso_productos_db = []

@app.get("/productos/", response_model=List[Productos])
def get_productos():
    return falso_productos_db

@app.post("/productos/", response_model=Productos)
def create_producto(producto: Productos):
    producto.id = str(uuid.uuid4())
    falso_productos_db.append(producto)
    return producto

@app.get("/productos/{producto_id}", response_model=Productos)
def get_producto(producto_id: str):
    producto=next((p for p in falso_productos_db if p.id == producto_id), None)
    if producto is None:
        raise HTTPException(status_code=404, detail="not found")
    return producto

@app.put("/productos/{producto_id}", response_model=Productos)
def update_producto(producto_id: str, updated_producto: Productos):
    producto=next((p for p in falso_productos_db if p.id == producto_id), None)
    if producto is None:
        raise HTTPException(status_code=404, detail="not found")
    update_producto.id = producto_id
    index=falso_productos_db.index(producto)
    falso_productos_db[index] = updated_producto
    return updated_producto

@app.delete("/productos/{producto_id}", response_model=Productos)
def delete_producto(producto_id: str):
    producto=next((p for p in falso_productos_db if p.id == producto_id), None)
    if producto is None:
        raise HTTPException(status_code=404, detail="not found")
    falso_productos_db.remove(producto)
    return producto