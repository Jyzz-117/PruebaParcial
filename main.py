from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

print("=" * 60)
print("CONFIGURACION DE BASE DE DATOS")
print("=" * 60)
print(f"USE_POSTGRESQL: {os.getenv('USE_POSTGRESQL', 'NO CONFIGURADO')}")
print(f"DB_HOST: {os.getenv('DB_HOST', 'NO CONFIGURADO')}")
print(f"DB_PORT: {os.getenv('DB_PORT', 'NO CONFIGURADO')}")
print(f"DB_NAME: {os.getenv('DB_NAME', 'NO CONFIGURADO')}")
print(f"DB_USER: {os.getenv('DB_USER', 'NO CONFIGURADO')}")
print("=" * 60)

from infrastructure.adapters.api.routes import router

app = FastAPI(
    title="HelpDeskPro - Sistema de Tickets de Soporte",
    description="Sistema de gestión de tickets con Arquitectura Hexagonal y Dependency Injection",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Bienvenido al Sistema HelpDeskPro",
        "version": "1.0.0",
        "documentacion": "/docs",
        "arquitectura": "Hexagonal (Ports & Adapters) + Dependency Injection"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "service": "HelpDeskPro"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

