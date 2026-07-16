from sqlalchemy.orm import Session
import models

def create_student(db: Session, student_data):
    new_student = models.Student(**student_data.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def create_workshop(db: Session, workshop_data):
    new_workshop = models.Workshop(**workshop_data.dict())
    db.add(new_workshop)
    db.commit()
    db.refresh(new_workshop)
    return new_workshop

def register_workshop(db: Session, reg_data):
    student = db.query(models.Student).filter(models.Student.id == reg_data.student_id).first()
    if not student:
        return None, "Student not found"
    if student.status != "ACTIVE":
        return None, "Student inactive"

    workshop = db.query(models.Workshop).filter(models.Workshop.id == reg_data.workshop_id).first()
    if not workshop:
        return None, "Workshop not found"
    if workshop.status != "OPEN":
        return None, "Workshop closed"

    existing = db.query(models.Registration).filter(
        models.Registration.student_id == reg_data.student_id,
        models.Registration.workshop_id == reg_data.workshop_id,
        models.Registration.status == "ACTIVE"
    ).first()
    if existing:
        return None, "Already registered"

    count = db.query(models.Registration).filter(
        models.Registration.workshop_id == reg_data.workshop_id,
        models.Registration.status == "ACTIVE"
    ).count()
    if count >= workshop.maximum_participants:
        return None, "Workshop full"

    new_reg = models.Registration(**reg_data.dict())
    db.add(new_reg)
    db.commit()
    db.refresh(new_reg)
    return new_reg, None

def cancel_registration(db: Session, reg_id: int):
    reg = db.query(models.Registration).filter(models.Registration.id == reg_id).first()
    if not reg:
        return None, "Registration not found"
    if reg.status != "ACTIVE":
        return None, "Registration already cancelled"

    reg.status = "CANCELLED"
    db.commit()
    db.refresh(reg)
    return reg, None
