from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.contact import Contact
from app.schemas.contact import ContactSchema

from datetime import date

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/create")
async def create_page(request: Request):

    return templates.TemplateResponse(
        request = request,
        name = "form.html",
        context = {
            "request": request,
        }
    )


@router.post("/api/create")
async def create_contact(
    name: str = Form(...),
    address: str = Form(...),
    birthday: date = Form(...),
    phone_number: str = Form(...),
    db: Session = Depends(get_db)
):

    try:
        new_contact = Contact(
            name = name,
            birthday = birthday,
            address = address,
            phone_number = phone_number
        )

        db.add(new_contact)
        db.commit()
        db.refresh(new_contact)

        return RedirectResponse(
            url="/",
            status_code=303
        )

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500)
