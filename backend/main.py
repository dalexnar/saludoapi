from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
import models
import database

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Saludo API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SaludoCreate(BaseModel):
    nombre: str

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Saludos"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/saludo/{nombre}")
def saludar(nombre: str):
    return {"mensaje": f"Hola, {nombre}!"}

@app.post("/guardar")
def guardar_saludo(saludo: SaludoCreate, db: Session = Depends(database.get_db)):
    db_saludo = models.Saludo(nombre=saludo.nombre)
    db.add(db_saludo)
    db.commit()
    db.refresh(db_saludo)
    return db_saludo

@app.get("/registros")
def ver_registros(db: Session = Depends(database.get_db)):
    return db.query(models.Saludo).all()
