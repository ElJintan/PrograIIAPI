from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/veterinarios/create", response_model=schemas.VeterinarioOut)
def create_veterinario(veterinario: schemas.VeterinarioCreate, db: Session = Depends(get_db)):
    return crud.create_veterinario(db, veterinario)

@app.post("/veterinarios/update", response_model=schemas.VeterinarioOut)
def update_veterinario(veterinario: schemas.VeterinarioUpdate, db: Session = Depends(get_db)):
    db_vet = crud.update_veterinario(db, veterinario)
    if not db_vet:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_vet

@app.get("/veterinarios/all", response_model=list[schemas.VeterinarioOut])
def get_veterinarios(db: Session = Depends(get_db)):
    return crud.get_veterinarios(db)

@app.get("/veterinarios/v_id={vet_id}", response_model=schemas.VeterinarioOut)
def get_veterinario_by_id(vet_id: int, db: Session = Depends(get_db)):
    db_vet = crud.get_veterinario_by_id(db, vet_id)
    if not db_vet:
        raise HTTPException(status_code=404, detail="Veterinario no encontrado")
    return db_vet
