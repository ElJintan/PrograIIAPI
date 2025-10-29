from pydantic import BaseModel

class VeterinarioBase(BaseModel):
    nombre: str
    especialidad: str
    telefono: str

class VeterinarioCreate(VeterinarioBase):
    pass

class VeterinarioUpdate(VeterinarioBase):
    id: int

class VeterinarioOut(VeterinarioBase):
    id: int
    class Config:
        orm_mode = True
