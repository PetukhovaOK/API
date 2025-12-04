from pydantic import BaseModel, Field             # Field позволяет передавать доп параметры для полей (знач. по умолчанию, описание полей, числовые/строковые ограничения, элайсы, правила валидации и тд)
from typing import Optional, List, Dict, Tuple, Any, Literal

from example_Pydantic1 import response


# class UserResponse(BaseModel):
#
#     id: int
#     name: str
#     age: int= Field(ge= 18, le=25)                 # основные по числовым: ge= Greater or Equal (больше или равно), gt= Greater Than (больше чем), le= Less or Equal (меньше или равно), lt=  Less Than (меньше чем)
#     # age: Optional[int] = None
#     friends: Tuple
#     status: Literal["active", "canceled", "draft"]
#
# user_data = {
#     "id": 3,
#     "name": "Olya",
#     "age": 23,
#     "friends": ("Anya", 43, True),
#     "status": "active"
# }
#
# user = UserResponse(**user_data)



# class UserResponse(BaseModel):
#
#      # ДЛЯ СТРОКОВЫХ:
#      username: str = Field(min_length=3, max_length= 15)
#      password: str = Field(min_length=5)
#
# response = {
#     "username": "Olya",
#     "password": "qazws546"
# }
#
# user = UserResponse(**response)


# ЭЛАЙСЫ:

class UserResponse(BaseModel):

    id: int
    first_name: str = Field(alias="firstName")
    user_status: str = Field(alias="userStatus")
    admin: bool

response = {
    "id": 37,
    "firstName": "Olya",
    "userStatus": "active",
    "admin": True
}

user = UserResponse(**response)
print(user.user_status)   # можно запринтить и получить результат по питоновски, хотя в ответе сервера у нас кэмэлкейс. это благодаря элайсам
