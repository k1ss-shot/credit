from sqlalchemy.orm import Session
import models, schemas

def create_application(db: Session, application: schemas.ApplicationCreate) -> models.Application:
    db_app = models.Application(
        first_name=application.first_name,
        last_name=application.last_name,
        middle_name=application.middle_name,
        phone=application.phone,
        credit=application.credit,
    )
    db.add(db_app)
    db.commit()
    db.refresh(db_app)
    return db_app

def get_applications(db: Session):
    return db.query(models.Application).all()

def get_application_by_id(db: Session, application_id: int):
    return db.query(models.Application).filter(models.Application.id == application_id).first()

def update_application_status(db: Session, application_id: int, status: str):
    db_app = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_app:
        return None
    db_app.status = status
    db.commit()
    db.refresh(db_app)
    return db_app

