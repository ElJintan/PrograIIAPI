from sqlalchemy.orm import Session
import models, schemas

def create_veterinario(db: Session, veterinario: schemas.VeterinarioCreate):
    db_vet = models.Veterinario(**veterinario.dict())
    db.add(db_vet)
    db.commit()
    db.refresh(db_vet)
    return db_vet

def update_veterinario(db: Session, veterinario: schemas.VeterinarioUpdate):
    db_vet = db.query(models.Veterinario).filter(models.Veterinario.id == veterinario.id).first()
    if db_vet:
        db_vet.nombre = veterinario.nombre
        db_vet.especialidad = veterinario.especialidad
        db_vet.telefono = veterinario.telefono
        db.commit()
        db.refresh(db_vet)
    return db_vet

def get_veterinarios(db: Session):
    return db.query(models.Veterinario).all()

def get_veterinario_by_id(db: Session, vet_id: int):
    return db.query(models.Veterinario).filter(models.Veterinario.id == vet_id).first()
