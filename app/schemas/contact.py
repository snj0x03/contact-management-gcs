from datetime import date

from pydantic import BaseModel

class ContactSchema(BaseModel):
    name: str
    birthday: date
    address: str
    phone_number: str

