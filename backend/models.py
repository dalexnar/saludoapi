from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

class Saludo(Base):
    __tablename__ = "saludos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), nullable=False)
    fecha = Column(DateTime(timezone=True), server_default=func.now())
