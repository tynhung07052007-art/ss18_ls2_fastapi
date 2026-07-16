from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, services

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return services.create_student(db, student)

@app.get("/students", response_model=list[schemas.StudentResponse])
def list_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()

@app.post("/workshops", response_model=schemas.WorkshopResponse)
def create_workshop(workshop: schemas.WorkshopCreate, db: Session = Depends(get_db)):
    return services.create_workshop(db, workshop)

@app.get("/workshops", response_model=list[schemas.WorkshopResponse])
def list_workshops(db: Session = Depends(get_db)):
    return db.query(models.Workshop).all()

@app.get("/workshops/{id}", response_model=schemas.WorkshopResponse)
def get_workshop(id: int, db: Session = Depends(get_db)):
    workshop = db.query(models.Workshop).filter(models.Workshop.id == id).first()
    if not workshop:
        raise HTTPException(status_code=404, detail="Workshop not found")
    return workshop

@app.post("/registrations", response_model=schemas.RegistrationResponse, status_code=201)
def register_workshop(reg: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    new_reg, error = services.register_workshop(db, reg)
    if error:
        if "not found" in error:
            raise HTTPException(status_code=404, detail=error)
        else:
            raise HTTPException(status_code=400, detail=error)
    return new_reg

@app.delete("/registrations/{id}")
def cancel_registration(id: int, db: Session = Depends(get_db)):
    reg, error = services.cancel_registration(db, id)
    if error:
        if "not found" in error:
            raise HTTPException(status_code=404, detail=error)
        else:
            raise HTTPException(status_code=400, detail=error)
    return {"message": "Registration cancelled successfully", "id": reg.id}
