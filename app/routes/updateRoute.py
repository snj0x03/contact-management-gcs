from datetime import date

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import exc
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.contact import Contact
from app.schemas.contact import ContactSchema

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/update/{id}")
async def update_page(id: int, request: Request, db: Session = Depends(get_db)): 

    contact = db.query(Contact).filter(Contact.id == id).first()


    return templates.TemplateResponse(
        request = request,
        name = "form.html",
        context = {
            "request": request,
            "contact": contact
        }
    )


@router.post("/api/update/{id}")
async def update_contact(
    id: int, 
    name: str = Form(...), 
    address: str = Form(...), 
    birthday: date = Form(...), 
    phone_number: str = Form(...), 
    db: Session = Depends(get_db)
):

    try: 
        prev_contact = db.query(Contact).filter(Contact.id == id).first()

        prev_contact.name = name
        prev_contact.address = address
        prev_contact.birthday = birthday
        prev_contact.phone_number = phone_number

        db.commit()
        db.refresh(prev_contact)

        return RedirectResponse(
            url="/",
            status_code=303
        )

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500)
                

