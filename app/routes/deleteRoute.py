from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.routing import request_response
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.contact import Contact
from app.schemas.contact import ContactSchema

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/delete/{id}")
async def delete_page(id: int, request: Request, db: Session= Depends(get_db)):

    return templates.TemplateResponse(
        request = request,
        name = "delete.html",
        context = { "delete_id": id }
    )


@router.post("/api/delete/{id}")
async def delete_contact(id: int, db: Session = Depends(get_db)):
    try:
        contact = db.query(Contact).filter(Contact.id == id).first()
        db.delete(contact)
        db.commit()
        return RedirectResponse(url="/", status_code=303)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500)

