from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routes import listRoute, createRoute, updateRoute, deleteRoute
from app.database.connection import Base, close_connector, engine

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

Base.metadata.create_all(bind=engine)   

templates = Jinja2Templates(directory="app/templates")

app.include_router(listRoute.router)
app.include_router(createRoute.router)
app.include_router(updateRoute.router)
app.include_router(deleteRoute.router)

@app.on_event("shutdown")
def shutdown():
    engine.dispose()
    close_connector()


