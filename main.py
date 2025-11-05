from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Cargar variables de entorno desde .env PRIMERO, antes de importar otros módulos
load_dotenv()

# Verificar que las variables se cargaron
print("=" * 60)
print("🔧 CONFIGURACIÓN DE BASE DE DATOS")
print("=" * 60)
print(f"USE_POSTGRESQL: {os.getenv('USE_POSTGRESQL', 'NO CONFIGURADO')}")
print(f"DB_HOST: {os.getenv('DB_HOST', 'NO CONFIGURADO')}")
print(f"DB_PORT: {os.getenv('DB_PORT', 'NO CONFIGURADO')}")
print(f"DB_NAME: {os.getenv('DB_NAME', 'NO CONFIGURADO')}")
print(f"DB_USER: {os.getenv('DB_USER', 'NO CONFIGURADO')}")
print("=" * 60)

from infrastructure.adapters.api.routes import router

# Crear instancia de FastAPI
app = FastAPI(
    title="HelpDeskPro - Sistema de Tickets de Soporte",
    description="Sistema de gestión de tickets con Arquitectura Hexagonal y Dependency Injection",
    version="1.0.0"
)

# Configurar CORS para permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir las rutas
app.include_router(router)


@app.get("/", tags=["Root"])
async def root():
    """Endpoint raíz con información del sistema"""
    return {
        "message": "Bienvenido al Sistema HelpDeskPro",
        "version": "1.0.0",
        "documentacion": "/docs",
        "arquitectura": "Hexagonal (Ports & Adapters) + Dependency Injection"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Endpoint para verificar el estado del sistema"""
    return {"status": "healthy", "service": "HelpDeskPro"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

