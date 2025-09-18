from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from datetime import date, timedelta
from . import models, schemas

def create_contact(db: Session, data: schemas.ContactCreate) -> models.Contact:
    contact = models.Contact(**data.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact

def get_contact(db: Session, contact_id: int) -> models.Contact | None:
    return db.get(models.Contact, contact_id)

def list_contacts(
    db: Session,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[models.Contact]:
    stmt = select(models.Contact)
    if any([first_name, last_name, email]):
        filters = []
        if first_name:
            filters.append(models.Contact.first_name.ilike(f"%{first_name}%"))
        if last_name:
            filters.append(models.Contact.last_name.ilike(f"%{last_name}%"))
        if email:
            filters.append(models.Contact.email.ilike(f"%{email}%"))
        stmt = stmt.where(or_(*filters))
    stmt = stmt.offset(skip).limit(limit)
    return list(db.scalars(stmt).all())

def update_contact(db: Session, contact: models.Contact, data: schemas.ContactUpdate) -> models.Contact:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(contact, field, value)
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact

def delete_contact(db: Session, contact: models.Contact) -> None:
    db.delete(contact)
    db.commit()

def birthdays_next_7_days(db: Session) -> list[models.Contact]:

    today = date.today()
    end = today + timedelta(days=7)
    contacts = list(db.scalars(select(models.Contact)).all())

    def is_within_next_7_days(bday: date) -> bool:
        this_year = bday.replace(year=today.year)
        if this_year < today:
            this_year = this_year.replace(year=today.year + 1)
        return today <= this_year <= end

    return [c for c in contacts if is_within_next_7_days(c.birthday)]
