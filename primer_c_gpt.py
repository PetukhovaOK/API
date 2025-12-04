from pydantic import BaseModel
from typing import Dict

class ContactsModel(BaseModel):
    email: str
    phone: str

class ProfileModel(BaseModel):
    age: int
    city: str
    contacts: ContactsModel

class UserModel(BaseModel):
    id: int
    name: str
    profile: ProfileModel

class MetaModel(BaseModel):
    request_id: str
    timestamp: str

class MainModel(BaseModel):
    status: str
    data: Dict[str, UserModel]
    meta: MetaModel

response = {
    "status": "success",
    "data": {
        "user": {
            "id": 101,
            "name": "Иван Петров",
            "profile": {
                "age": 29,
                "city": "Москва",
                "contacts": {
                    "email": "ivan.petrov@example.com",
                    "phone": "+7 999 123-45-67"
                }
            }
        }
    },
    "meta": {
        "request_id": "abc123",
        "timestamp": "2025-12-03T16:50:00Z"
    }
}

model = MainModel(**response)