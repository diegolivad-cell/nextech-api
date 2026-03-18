from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import productos, usuarios

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="NexTech API",
    description="API REST para la tienda de tecnología NexTech Guatemala",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(productos.router)
app.include_router(usuarios.router)

@app.get("/")
def root():
    return {
        "mensaje": "Bienvenido a NexTech API ",
        "docs": "/docs",
        "version": "1.0.0"
    }