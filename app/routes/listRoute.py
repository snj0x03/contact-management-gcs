from fastapi import APIRouter, Depends, Request 
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.contact import Contact

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
async def index(request: Request, db: Session = Depends(get_db)):

    contacts = db.query(Contact).all()

    return templates.TemplateResponse(
        request = request,
        name = "list.html",
        context = {
            "request": request,
            "contacts": contacts,
        }
    )
