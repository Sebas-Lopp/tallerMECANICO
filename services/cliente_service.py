from sqlalchemy.orm import Session
from repositories.cliente_repository import ClienteRepository
from schemas.cliente_schema import ClienteCreate
from fastapi import HTTPException

# Instanciamos el repositorio
cliente_repo = ClienteRepository()

class ClienteService:
    def obtener_clientes(self, db: Session):
        return cliente_repo.obtener_todos(db)

    def crear_cliente(self, db: Session, cliente: ClienteCreate):
        # Aquí irían las reglas de negocio (ej. validar si el email ya existe)
        # Por ahora, simplemente pasa la orden al repositorio
        return cliente_repo.crear(db, cliente)