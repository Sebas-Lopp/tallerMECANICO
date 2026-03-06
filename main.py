from fastapi import FastAPI
from database import engine, Base
from routers import cliente_router

# Esto crea las tablas en MySQL si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Taller Mecánico")

# Aquí registramos las rutas (endpoints)
app.include_router(cliente_router.router)
# Cuando crees los otros, los agregas así:
# app.include_router(vehiculo_router.router)
# app.include_router(orden_servicio_router.router)