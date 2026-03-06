from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas.cliente_schema import ClienteCreate, ClienteResponse
from services.cliente_service import ClienteService

# Creamos el router
router = APIRouter(prefix="/clientes", tags=["Clientes"])
cliente_service = ClienteService()

@router.get("/", response_model=List[ClienteResponse])
def leer_clientes(db: Session = Depends(get_db)):
    return cliente_service.obtener_clientes(db)

@router.post("/", response_model=ClienteResponse)
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.crear_cliente(db, cliente)