from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import SessionLocal, engine, Base
from auth import create_access_token, get_current_user

app = FastAPI()
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/token")
def login():
    access_token = create_access_token(data={"sub": "admin"})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/applications/", response_model=schemas.ApplicationOut)
def create_application(application: schemas.ApplicationCreate, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return crud.create_application(db, application)


@app.get("/applications/", response_model=List[schemas.ApplicationOut])
def get_applications(db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return crud.get_applications(db)


@app.get("/applications/{application_id}", response_model=schemas.ApplicationOut)
def get_application_by_id(application_id: int, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    db_app = crud.get_application_by_id(db, application_id)
    if not db_app:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_app


@app.put("/applications/{application_id}/status", response_model=schemas.ApplicationOut)
def update_application_status(application_id: int, status: schemas.StatusEnum, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    db_app = crud.update_application_status(db, application_id, status)
    if not db_app:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_app
