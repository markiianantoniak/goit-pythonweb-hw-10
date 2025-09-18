from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..db import get_db
from .. import schemas, crud, models

router = APIRouter(prefix="/contacts", tags=["contacts"])

@router.post("", response_model=schemas.ContactOut, status_code=status.HTTP_201_CREATED)
def create_contact(payload: schemas.ContactCreate, db: Session = Depends(get_db)):
    return crud.create_contact(db, payload)

@router.get("", response_model=list[schemas.ContactOut])
def list_contacts(
    first_name: str | None = Query(None, description="Пошук за ім’ям (частковий збіг)"),
    last_name: str | None = Query(None, description="Пошук за прізвищем (частковий збіг)"),
    email: str | None = Query(None, description="Пошук за email (частковий збіг)"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    return crud.list_contacts(db, first_name, last_name, email, skip, limit)

@router.get("/{contact_id}", response_model=schemas.ContactOut)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Контакт не знайдено")
    return contact

@router.put("/{contact_id}", response_model=schemas.ContactOut)
def update_contact(contact_id: int, payload: schemas.ContactUpdate, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Контакт не знайдено")
    return crud.update_contact(db, contact, payload)

@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Контакт не знайдено")
    crud.delete_contact(db, contact)
    return

@router.get("/upcoming/birthdays", response_model=list[schemas.ContactOut])
def upcoming_birthdays(db: Session = Depends(get_db)):
    return crud.birthdays_next_7_days(db)
