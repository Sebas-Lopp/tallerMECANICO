from sqlalchemy.orm import Session
from models.cliente_model import Cliente
from schemas.cliente_schema import ClienteCreate

class ClienteRepository:
    def obtener_todos(self, db: Session):
        return db.query(Cliente).all()

    def crear(self, db: Session, cliente: ClienteCreate):
        nuevo_cliente = Cliente(
            nombre=cliente.nombre,
            telefono=cliente.telefono,
            email=cliente.email
        )
        db.add(nuevo_cliente)
        db.commit()
        db.refresh(nuevo_cliente)
        return nuevo_cliente