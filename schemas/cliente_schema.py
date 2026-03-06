from pydantic import BaseModel
from typing import Optional

# Base con los datos comunes
class ClienteBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    email: str

# Esquema para crear (recibe lo mismo que el base)
class ClienteCreate(ClienteBase):
    pass

# Esquema para responder (incluye el ID que genera la BD)
class ClienteResponse(ClienteBase):
    id: int

    class Config:
        from_attributes = True # Permite leer datos de modelos SQLAlchemy