from sqlalchemy import Column, Integer, String
from database import Base

class Veterinario(Base):
    __tablename__ = "veterinarios"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    especialidad = Column(String)
    telefono = Column(String)